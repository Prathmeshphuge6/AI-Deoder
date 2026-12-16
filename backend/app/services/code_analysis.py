import ast
import re
from typing import List, Dict, Any, Tuple
from app.schemas import CodeErrorItem, ASTSummary, CodeAnalyzeResponse

PYTHON_BUILTINS_TO_CHECK = {"list", "dict", "str", "int", "float", "sum", "max", "min", "type", "id", "len", "print", "input", "range"}


class CodeAnalysisService:

    @staticmethod
    def analyze(code: str) -> CodeAnalyzeResponse:
        code = code.replace("\r\n", "\n")
        lines = code.split("\n")
        total_lines = len(lines)
        errors: List[CodeErrorItem] = []
        warnings: List[CodeErrorItem] = []

        # Check line-by-line heuristic checks for common beginner syntax traps
        heuristic_errors = CodeAnalysisService._detect_syntax_traps(code, lines)

        # Step 1: AST Parsing Check
        syntax_ast = None
        try:
            syntax_ast = ast.parse(code)
            # Step 2: Compile Check
            compile(code, "<code_workspace>", "exec")
        except SyntaxError as e:
            suggestion = CodeAnalysisService._suggest_for_syntax_error(e, lines)
            errors.append(CodeErrorItem(
                line=e.lineno or 1,
                column=e.offset or 1,
                end_line=getattr(e, "end_lineno", e.lineno),
                message=f"Syntax Error: {e.msg}",
                error_type="SyntaxError",
                suggestion=suggestion
            ))
            # Merge any heuristic errors that might provide even better context
            for h in heuristic_errors:
                if not any(err.line == h.line for err in errors):
                    errors.append(h)

            return CodeAnalyzeResponse(
                is_valid=False,
                errors=errors,
                warnings=warnings,
                ast_summary=ASTSummary(),
                metrics={"total_lines": total_lines, "char_count": len(code), "status": "Syntax Error Detected"}
            )
        except Exception as e:
            errors.append(CodeErrorItem(
                line=1,
                column=1,
                message=f"Compilation error: {str(e)}",
                error_type=type(e).__name__,
                suggestion="Check for malformed character encodings, unbalanced quotes, or invalid Python tokens."
            ))
            return CodeAnalyzeResponse(
                is_valid=False,
                errors=errors,
                warnings=warnings,
                ast_summary=ASTSummary(),
                metrics={"total_lines": total_lines, "char_count": len(code), "status": "Error"}
            )

        # If AST succeeded, analyze tree nodes
        ast_summary = CodeAnalysisService._extract_ast_summary(syntax_ast)

        # Check semantic beginner warnings
        warnings.extend(CodeAnalysisService._detect_ast_warnings(syntax_ast, lines))

        # Check indentation consistency
        indent_warning = CodeAnalysisService._check_indentation(lines)
        if indent_warning:
            warnings.append(indent_warning)

        metrics = {
            "total_lines": total_lines,
            "char_count": len(code),
            "node_count": ast_summary.nodes_count,
            "has_functions": len(ast_summary.functions_defined) > 0,
            "has_classes": len(ast_summary.classes_defined) > 0,
            "status": "Code Passed Syntax & AST Check"
        }

        return CodeAnalyzeResponse(
            is_valid=True,
            errors=[],
            warnings=warnings,
            ast_summary=ast_summary,
            metrics=metrics
        )

    @staticmethod
    def _suggest_for_syntax_error(e: SyntaxError, lines: List[str]) -> str:
        msg = (e.msg or "").lower()
        lineno = e.lineno or 1
        line_content = lines[lineno - 1] if 0 < lineno <= len(lines) else ""

        if "expected ':'" in msg or "was never closed" in msg:
            if any(keyword in line_content for keyword in ["if ", "elif ", "else", "for ", "while ", "def ", "class ", "try", "except", "finally"]):
                return "Did you forget a colon ':' at the end of your block header statement?"
            return "Make sure all open parentheses '(', brackets '[', or braces '{' are properly closed."
        
        if "invalid syntax" in msg:
            if "=" in line_content and not "==" in line_content and any(k in line_content for k in ["if ", "elif ", "while "]):
                return "In conditional statements, use double equals '==' for equality comparison, not a single '=' (which is assignment)."
            if line_content.strip().endswith("then") or line_content.strip().endswith("do"):
                return "Python does not use 'then' or 'do' keywords. Use a colon ':' at the end of the line instead."
            return "Check for missing commas between arguments/list items, unmatched quotes, or misspelled keywords."

        if "unexpected indent" in msg or "unindent does not match" in msg:
            return "Indentation error! Make sure your indentation is uniform (use 4 spaces consistently). Never mix tabs and spaces."

        return "Review the line and the line immediately before it for missing colons, commas, or parentheses."

    @staticmethod
    def _detect_syntax_traps(code: str, lines: List[str]) -> List[CodeErrorItem]:
        traps: List[CodeErrorItem] = []
        for i, line in enumerate(lines, 1):
            stripped = line.strip()
            # Missing colon on control flow statements
            for kw in ["if", "elif", "else", "for", "while", "def", "class", "try", "finally"]:
                pattern = rf"^{kw}(\s+.*)?$"
                if re.match(pattern, stripped) and not stripped.endswith(":") and not stripped.endswith("\\") and not stripped.startswith("#"):
                    # Check if it has comment at end
                    code_part = stripped.split("#")[0].strip()
                    if not code_part.endswith(":"):
                        traps.append(CodeErrorItem(
                            line=i,
                            column=len(line),
                            message=f"Missing colon ':' at the end of '{kw}' header statement",
                            error_type="SyntaxWarning",
                            suggestion=f"Add a ':' at the end of line {i}: '{code_part}:'"
                        ))
            # Single equals in if/while
            if re.match(r"^\s*(if|while|elif)\s+[^=!<>]+\s*=\s*[^=]", line):
                traps.append(CodeErrorItem(
                    line=i,
                    column=line.find("=") + 1,
                    message="Single '=' used in conditional statement. Single '=' is variable assignment, not equality.",
                    error_type="LogicalError",
                    suggestion="Replace '=' with '==' to test for equality."
                ))
        return traps

    @staticmethod
    def _extract_ast_summary(tree: ast.AST) -> ASTSummary:
        functions = []
        classes = []
        loops = 0
        conditionals = 0
        imports = []
        node_count = 0

        for node in ast.walk(tree):
            node_count += 1
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                functions.append(node.name)
            elif isinstance(node, ast.ClassDef):
                classes.append(node.name)
            elif isinstance(node, (ast.For, ast.AsyncFor, ast.While)):
                loops += 1
            elif isinstance(node, ast.If):
                conditionals += 1
            elif isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ""
                for alias in node.names:
                    imports.append(f"{module}.{alias.name}")

        return ASTSummary(
            functions_defined=functions,
            classes_defined=classes,
            loops_count=loops,
            conditionals_count=conditionals,
            imports=imports,
            nodes_count=node_count
        )

    @staticmethod
    def _detect_ast_warnings(tree: ast.AST, lines: List[str]) -> List[CodeErrorItem]:
        warnings: List[CodeErrorItem] = []

        for node in ast.walk(tree):
            # Check shadowing built-ins
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id in PYTHON_BUILTINS_TO_CHECK:
                        warnings.append(CodeErrorItem(
                            line=node.lineno,
                            column=node.col_offset + 1,
                            message=f"Overwriting built-in Python name '{target.id}'",
                            error_type="NamingWarning",
                            suggestion=f"Avoid using '{target.id}' as a variable name. Use something descriptive like 'my_{target.id}' or '{target.id}_items'."
                        ))

            # Check division by zero literal
            if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Mod)):
                if isinstance(node.right, ast.Constant) and node.right.value == 0:
                    warnings.append(CodeErrorItem(
                        line=node.lineno,
                        column=node.col_offset + 1,
                        message="Division or modulo by zero detected",
                        error_type="ZeroDivisionError",
                        suggestion="Dividing by 0 raises ZeroDivisionError at runtime. Check the denominator."
                    ))

            # Check while True without break
            if isinstance(node, ast.While):
                is_constant_true = (
                    isinstance(node.test, ast.Constant) and node.test.value is True
                )
                if is_constant_true:
                    has_break = any(isinstance(sub, (ast.Break, ast.Return)) for sub in ast.walk(node))
                    if not has_break:
                        warnings.append(CodeErrorItem(
                            line=node.lineno,
                            column=node.col_offset + 1,
                            message="Potential infinite loop: 'while True' has no break or return statement",
                            error_type="InfiniteLoopWarning",
                            suggestion="Include a termination condition with a 'break' statement inside the loop."
                        ))

            # Check comparison with None using == instead of 'is'
            if isinstance(node, ast.Compare):
                for op, comp in zip(node.ops, node.comparators):
                    if isinstance(op, (ast.Eq, ast.NotEq)) and isinstance(comp, ast.Constant) and comp.value is None:
                        warnings.append(CodeErrorItem(
                            line=node.lineno,
                            column=node.col_offset + 1,
                            message="Comparing with 'None' using '==' or '!='",
                            error_type="StyleWarning",
                            suggestion="Use 'is None' or 'is not None' for idiomatic and safer identity checks in Python."
                        ))

            # Check bare except
            if isinstance(node, ast.ExceptHandler) and node.type is None:
                warnings.append(CodeErrorItem(
                    line=node.lineno,
                    column=node.col_offset + 1,
                    message="Bare 'except:' clause catches all exceptions, including KeyboardInterrupt and SystemExit",
                    error_type="ExceptionHandlingWarning",
                    suggestion="Specify the concrete exception type, e.g., 'except Exception:' or 'except ValueError:'."
                ))

        return warnings

    @staticmethod
    def _check_indentation(lines: List[str]) -> Any:
        has_tabs = False
        has_spaces = False
        for line in lines:
            leading = line[:len(line) - len(line.lstrip())]
            if "\t" in leading:
                has_tabs = True
            if " " in leading:
                has_spaces = True

        if has_tabs and has_spaces:
            return CodeErrorItem(
                line=1,
                column=1,
                message="Mixed tabs and spaces used for indentation",
                error_type="IndentationWarning",
                suggestion="Configure your editor to convert tabs to 4 spaces to prevent TabError and tricky bugs."
            )
        return None
