import { useState } from "react";
import { generateEmailDraft } from "../api";

export default function EmailForm({ setError, setLoading, setResult }) {
  const [message, setMessage] = useState("");
  const [tone, setTone] = useState("formal");
  const [recipient, setRecipient] = useState("");

  async function handleSubmit(event) {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      const data = await generateEmailDraft(message, tone, recipient);
      setResult({
        draft: data.draft || "",
        intent: data.intent || "",
        tone: data.tone || "",
      });
    } catch (err) {
      setError(err.message || "Unable to generate draft.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} style={styles.card}>
      <div style={styles.fieldGroup}>
        <label htmlFor="tone" style={styles.label}>
          Tone
        </label>
        <select
          id="tone"
          value={tone}
          onChange={(event) => setTone(event.target.value)}
          style={styles.select}
        >
          <option value="formal">Formal</option>
          <option value="casual">Casual</option>
          <option value="assertive">Assertive</option>
        </select>
      </div>
      <div style={styles.fieldGroup}>
        <label htmlFor="recipient" style={styles.label}>
          Recipient
        </label>
        <input
          id="recipient"
          type="text"
          value={recipient}
          onChange={(event) => setRecipient(event.target.value)}
          placeholder="Hiring manager, client, teammate..."
          style={styles.input}
        />
      </div>
      <div style={styles.fieldGroup}>
        <label htmlFor="message" style={styles.label}>
          Original email or prompt
        </label>
        <textarea
          id="message"
          value={message}
          onChange={(event) => setMessage(event.target.value)}
          placeholder="Paste an email, meeting follow-up, or a rough prompt."
          required
          style={styles.textarea}
        />
      </div>
      <button type="submit" style={styles.button}>
        Generate draft
      </button>
    </form>
  );
}

const styles = {
  card: {
    display: "grid",
    gap: "16px",
    padding: "24px",
    backgroundColor: "#ffffff",
    border: "1px solid #dbe3f0",
    borderRadius: "8px",
    boxShadow: "0 18px 40px rgba(15, 23, 42, 0.08)",
  },
  fieldGroup: {
    display: "grid",
    gap: "8px",
  },
  label: {
    fontSize: "14px",
    fontWeight: 600,
  },
  input: {
    padding: "12px 14px",
    borderRadius: "8px",
    border: "1px solid #cbd5e1",
    font: "inherit",
    color: "#0f172a",
    backgroundColor: "#f8fafc",
  },
  textarea: {
    minHeight: "240px",
    padding: "14px",
    borderRadius: "8px",
    border: "1px solid #cbd5e1",
    resize: "vertical",
    font: "inherit",
    color: "#0f172a",
    backgroundColor: "#f8fafc",
  },
  select: {
    padding: "12px 14px",
    borderRadius: "8px",
    border: "1px solid #cbd5e1",
    font: "inherit",
    color: "#0f172a",
    backgroundColor: "#f8fafc",
  },
  button: {
    border: 0,
    borderRadius: "8px",
    padding: "14px 18px",
    backgroundColor: "#0f172a",
    color: "#ffffff",
    fontSize: "15px",
    fontWeight: 600,
    cursor: "pointer",
  },
};
