import { useState } from "react";
import axios from "axios";

function App() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const askQuestion = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/ask",
        {
          question: question,
        }
      );

      console.log(response.data);

      setAnswer(response.data.answer);
    } catch (error) {
      console.error(error);

      setAnswer(
        "Error: " +
          (error.response?.data?.detail ||
            error.message)
      );
    }
  };

  return (
    <div style={{ padding: "30px" }}>
      <h1>AI API Assistant</h1>

      <input
        type="text"
        value={question}
        onChange={(e) =>
          setQuestion(e.target.value)
        }
        placeholder="Ask about APIs..."
      />

      <button onClick={askQuestion}>
        Ask
      </button>

      <h3>Answer:</h3>

      <pre>{answer}</pre>
    </div>
  );
}

export default App;