import { useState, useEffect } from 'react';
import { api, type HealthStatus } from './services/api';
import { Navbar } from './components/Navbar';
import { Sidebar } from './components/Sidebar';
import { Dashboard } from './pages/Dashboard';
import { Tutor } from './pages/Tutor';
import { CodeLab } from './pages/CodeLab';
import { Quiz } from './pages/Quiz';
import { Progress } from './pages/Progress';

export function App() {
  const [activeTab, setActiveTab] = useState<string>('dashboard');
  const [health, setHealth] = useState<HealthStatus | null>(null);
  const [labCode, setLabCode] = useState<string | undefined>(undefined);
  const [tutorTopic, setTutorTopic] = useState<string>('Variables and Data Types');
  const [quizAttemptCount, setQuizAttemptCount] = useState<number>(0);

  const fetchHealthAndStats = async () => {
    try {
      const h = await api.getHealth();
      setHealth(h);
      const p = await api.getLearningProgress('Alex Rivera');
      setQuizAttemptCount(p.total_quizzes);
    } catch (e) {
      console.warn('API connection pending...', e);
    }
  };

  useEffect(() => {
    fetchHealthAndStats();
  }, []);

  const handleSendCodeToLab = (code: string) => {
    setLabCode(code);
    setActiveTab('codelab');
  };

  const handleSelectTopicForTutor = (topic: string) => {
    setTutorTopic(topic);
    setActiveTab('tutor');
  };

  const handleQuizCompleted = () => {
    fetchHealthAndStats();
  };

  return (
    <div className="min-h-screen bg-[#060913] text-gray-100 flex flex-col font-sans">
      {/* Top Navbar */}
      <Navbar
        health={health}
        activeTab={activeTab}
        setActiveTab={setActiveTab}
      />

      {/* Main Body with Sidebar + Content */}
      <div className="flex-1 flex flex-col lg:flex-row w-full max-w-[1600px] mx-auto">
        <Sidebar
          activeTab={activeTab}
          setActiveTab={setActiveTab}
          quizAttemptCount={quizAttemptCount}
        />

        <main className="flex-1 p-4 sm:p-6 lg:p-8 overflow-x-hidden">
          {activeTab === 'dashboard' && (
            <Dashboard
              setActiveTab={setActiveTab}
              setSelectedTopicForTutor={handleSelectTopicForTutor}
            />
          )}

          {activeTab === 'tutor' && (
            <Tutor
              initialTopic={tutorTopic}
              onSendCodeToLab={handleSendCodeToLab}
              setActiveTab={setActiveTab}
            />
          )}

          {activeTab === 'codelab' && (
            <CodeLab
              initialCode={labCode}
              onCodeChange={(c) => setLabCode(c)}
            />
          )}

          {activeTab === 'quiz' && (
            <Quiz
              setActiveTab={setActiveTab}
              onQuizCompleted={handleQuizCompleted}
            />
          )}

          {activeTab === 'progress' && (
            <Progress
              setActiveTab={setActiveTab}
              setSelectedTopicForTutor={handleSelectTopicForTutor}
            />
          )}
        </main>
      </div>
    </div>
  );
}

export default App;
