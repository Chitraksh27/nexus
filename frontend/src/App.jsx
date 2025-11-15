import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import ReactMarkdown from 'react-markdown';
import './App.css';

function App() {
  const [input, setInput] = useState("");
  const [messages, setMessages] = useState([]);
  const [sessionId, setSessionId] = useState(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState(null);
  const [darkMode, setDarkMode] = useState(() => {
    // Check localStorage or system preference
    const saved = localStorage.getItem('darkMode');
    if (saved !== null) return saved === 'true';
    return window.matchMedia('(prefers-color-scheme: dark)').matches;
  });
  const [username, setUsername] = useState('');
  const [sessionList, setSessionList] = useState([]);

  const navigate = useNavigate();
  const AUTH_TOKEN = localStorage.getItem('token');

  // Check authentication on mount
  useEffect(() => {
    const token = localStorage.getItem('token');
    const storedUsername = localStorage.getItem('username');
    
    if (!token) {
      navigate('/login');
    } else {
      setUsername(storedUsername || 'User');
    }
  }, [navigate]);

  // Fetch sessions list
  useEffect(() => {
    async function fetchSessions() {
      const token = localStorage.getItem("token");
      const res = await fetch("http://127.0.0.1:8000/api/sessions/", {
        headers: { Authorization: `Token ${token}` }
      });

      const data = await res.json();
      setSessionList(data);
    }

    fetchSessions();
  }, []);

  // Apply dark mode to document
  useEffect(() => {
    document.documentElement.setAttribute('data-theme', darkMode ? 'dark' : 'light');
    localStorage.setItem('darkMode', darkMode);
  }, [darkMode]);

  const toggleDarkMode = () => {
    setDarkMode(prev => !prev);
  };

  function handleLogout() {
    localStorage.removeItem("token");
    localStorage.removeItem("username");
    navigate("/");
  }

  async function loadSessionHistory(id) {
    const token = localStorage.getItem("token");

    const response = await fetch(`http://127.0.0.1:8000/api/history/${id}/`, {
      headers: { Authorization: `Token ${token}` }
    });

    const data = await response.json();
    setMessages(data); 
    setSessionId(id);
  }

  async function deleteSession(id) {
    const token = localStorage.getItem("token");

    const res = await fetch(`http://127.0.0.1:8000/api/session/${id}/delete/`, {
      method: "DELETE",
      headers: {
        "Authorization": `Token ${token}`
      }
    });

    if (res.ok) {
      // Remove from UI
      setSessionList(prev => prev.filter(s => s.id !== id));

      // If this session was open, clear UI
      if (sessionId === id) {
        setSessionId(null);
        setMessages([]);
      }
    }
  }

  async function handleSubmit(e) {
    e.preventDefault();

    if (!input.trim() || !AUTH_TOKEN) return;

    const userMessage = { sender : 'human', content: input};
    setMessages(prev => [...prev, userMessage]);
    setInput("");
    setIsLoading(true);
    setError(null);

    try {
      const response = await fetch("http://127.0.0.1:8000/api/chat/", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Authorization": `Token ${AUTH_TOKEN}`,
        },
        body: JSON.stringify({
          message: input,
          session_id: sessionId,
        }),
      });

      if (!response.ok) {
        const err = await response.json();
        throw new Error(err.error || `API Error: ${response.status}`);
      }
      const data = await response.json();

      const aiMessage = { sender: 'ai', content: data.response };
      setMessages(prev => [...prev, aiMessage]);
      setSessionId(data.session_id);
    } catch (err) {
      setError(err.message);
      const errorMessage = {
        sender: 'ai',
        content: "Sorry, I ran into an error. Please try again."
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div className = "chat-container">
      <div className="session-sidebar">
        <h3>Your Chats</h3>
        {sessionList.map(s => (
          <div className="session-row" key={s.id}>
            <button 
              className="session-button"
              onClick={() => loadSessionHistory(s.id)}
            >
              {`Session ${s.id.slice(0, 6)}...`}
            </button>

            <button 
              className="delete-btn" 
              onClick={(e) => {
                e.stopPropagation();
                deleteSession(s.id);
              }}
            >
              ✖
            </button>
          </div>
        ))}
      </div>
      <div className="chat-main">
        <div className="chat-header">
          <div className="header-left">
            <h2 className="chat-title">Nexus</h2>
            <span className="username-display">👤 {username}</span>
          </div>
          <div className="header-right">
            <button 
              className="theme-toggle" 
              onClick={toggleDarkMode}
              aria-label="Toggle dark mode"
              title={darkMode ? "Switch to light mode" : "Switch to dark mode"}
            >
              {darkMode ? '☀️' : '🌙'}
            </button>
            <button 
              className="logout-button"
              onClick={handleLogout}
              title="Sign out"
            >
              Sign Out
            </button>
          </div>
        </div>
        <div className = "message-list">
          {messages.map((msg, index) => (
            <div key = {index} className = {`message ${msg.sender}`}>
              <div className="message-content">
                <ReactMarkdown>{msg.content}</ReactMarkdown>
              </div>
            </div>
          ))}

          {isLoading && (
            <div className = "message ai"><p>...</p></div>
          )}

          {error && (
            <div className = "message error"><p>{error}</p></div>
          )}
        </div>

        <form className = "message-form" onSubmit = {handleSubmit}>
          <input
            type = "text"
            value = {input}
            onChange = {(e) => setInput(e.target.value)}
            placeholder = "Type your message..." disabled = {isLoading}
          />
          <button type = "submit" disabled = {isLoading}>Send</button>
        </form>
      </div>
    </div>
  );
}

export default App;