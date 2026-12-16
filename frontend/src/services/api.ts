import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 15000,
});

// Types
export interface HealthStatus {
  status: string;
  app: string;
  version: string;
  ai_provider: 'gemini' | 'demo';
  ai_model: string;
  gemini_configured: boolean;
}

export interface TopicItem {
  id: string;
  name: string;
  description: string;
  category: string;
  difficulty: string;
  icon: string;
  order: number;
}

export interface ChatMessageHistoryItem {
  role: string;
  content: string;
}

export interface TutorChatRequest {
  message: string;
  topic?: string;
  experience_level?: string;
  student_name?: string;
  history?: ChatMessageHistoryItem[];
}

export interface TutorChatResponse {
  response: string;
  mode: 'gemini' | 'demo';
  suggested_topics: string[];
  code_examples: string[];
}

export interface CodeErrorItem {
  line?: number;
  column?: number;
  end_line?: number;
  message: string;
  error_type: string;
  suggestion: string;
}

export interface ASTSummary {
  functions_defined: string[];
  classes_defined: string[];
  loops_count: number;
  conditionals_count: number;
  imports: string[];
  nodes_count: number;
}

export interface CodeAnalyzeResponse {
  is_valid: boolean;
  errors: CodeErrorItem[];
  warnings: CodeErrorItem[];
  ast_summary: ASTSummary;
  metrics: Record<string, any>;
}

export interface CodeRunResponse {
  stdout: string;
  stderr: string;
  exit_code: number;
  execution_time_ms: number;
  warning: string;
}

export interface ExplanationSection {
  section: string;
  text: string;
}

export interface CodeExplainResponse {
  explanation: string;
  breakdown: ExplanationSection[];
  mode: string;
}

export interface CodeDebugResponse {
  analysis: string;
  bug_type: string;
  suggested_fix: string;
  explanation: string;
  mode: string;
}

export interface QuizQuestionItem {
  id: number;
  topic: string;
  question: string;
  options: string[];
  difficulty: string;
}

export interface QuizAnswerResult {
  question_id: number;
  topic: string;
  question: string;
  options: string[];
  selected_option?: number;
  correct_option: number;
  is_correct: boolean;
  explanation: string;
}

export interface QuizSubmitResponse {
  attempt_id: number;
  student_name: string;
  score: number;
  total_questions: number;
  percentage: number;
  topic_breakdown: Record<string, { total: number; correct: number; accuracy: number }>;
  results: QuizAnswerResult[];
}

export interface QuizHistoryItem {
  id: number;
  score: number;
  total_questions: number;
  percentage: number;
  created_at: string;
}

export interface TopicPerformanceItem {
  topic: string;
  attempts: number;
  correct: number;
  accuracy_percentage: number;
  status: string;
}

export interface MistakeCategoryItem {
  category: string;
  count: number;
  percentage: number;
  description: string;
}

export interface RecentActivityItem {
  id: number;
  type: string;
  title: string;
  detail: string;
  status: string;
  timestamp: string;
}

export interface LearningProgressResponse {
  student_name: string;
  total_quizzes: number;
  average_score: number;
  best_score: number;
  total_code_analyses: number;
  total_code_runs: number;
  topic_performances: TopicPerformanceItem[];
  common_mistakes: MistakeCategoryItem[];
  suggested_topic: string;
  recommendation_reason: string;
  recent_activity: RecentActivityItem[];
  quiz_history: QuizHistoryItem[];
}

// API Methods
export const api = {
  getHealth: async (): Promise<HealthStatus> => {
    const res = await apiClient.get<HealthStatus>('/health');
    return res.data;
  },

  getTopics: async (): Promise<TopicItem[]> => {
    const res = await apiClient.get<TopicItem[]>('/api/v1/topics');
    return res.data;
  },

  tutorChat: async (payload: TutorChatRequest): Promise<TutorChatResponse> => {
    const res = await apiClient.post<TutorChatResponse>('/api/v1/tutor/chat', payload);
    return res.data;
  },

  analyzeCode: async (code: string, studentName = 'Alex Rivera'): Promise<CodeAnalyzeResponse> => {
    const res = await apiClient.post<CodeAnalyzeResponse>('/api/v1/code/analyze', {
      code,
      student_name: studentName,
    });
    return res.data;
  },

  runCode: async (code: string, studentName = 'Alex Rivera'): Promise<CodeRunResponse> => {
    const res = await apiClient.post<CodeRunResponse>('/api/v1/code/run', {
      code,
      student_name: studentName,
    });
    return res.data;
  },

  explainCode: async (
    code: string,
    topic = 'General',
    level = 'Beginner',
    studentName = 'Alex Rivera'
  ): Promise<CodeExplainResponse> => {
    const res = await apiClient.post<CodeExplainResponse>('/api/v1/code/explain', {
      code,
      topic,
      level,
      student_name: studentName,
    });
    return res.data;
  },

  debugCode: async (
    code: string,
    errorContext?: string,
    studentName = 'Alex Rivera'
  ): Promise<CodeDebugResponse> => {
    const res = await apiClient.post<CodeDebugResponse>('/api/v1/code/debug', {
      code,
      error_context: errorContext,
      student_name: studentName,
    });
    return res.data;
  },

  getQuizQuestions: async (): Promise<QuizQuestionItem[]> => {
    const res = await apiClient.get<QuizQuestionItem[]>('/api/v1/quiz/questions');
    return res.data;
  },

  submitQuiz: async (
    answers: Record<number, number>,
    studentName = 'Alex Rivera'
  ): Promise<QuizSubmitResponse> => {
    const res = await apiClient.post<QuizSubmitResponse>('/api/v1/quiz/submit', {
      answers,
      student_name: studentName,
    });
    return res.data;
  },

  getLearningProgress: async (studentName = 'Alex Rivera'): Promise<LearningProgressResponse> => {
    const res = await apiClient.get<LearningProgressResponse>('/api/v1/progress', {
      params: { student_name: studentName },
    });
    return res.data;
  },
};
