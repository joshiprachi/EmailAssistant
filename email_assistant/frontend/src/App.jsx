import { useState } from "react";
import EmailForm from "./components/EmailForm";
import EmailPreview from "./components/EmailPreview";

const initialResponse = {
  intent: "",
  tone: "",
  draft: "",
};

export default function App() {
  const [result, setResult] = useState(initialResponse);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  return (
    <main style={styles.page}>
      <section style={styles.shell}>
        <div style={styles.header}>
          <p style={styles.eyebrow}>AI Email Assistant</p>
          <h1 style={styles.title}>Draft sharper replies with a simple workflow.</h1>
        </div>
        <div style={styles.grid}>
          <EmailForm
            setError={setError}
            setLoading={setLoading}
            setResult={setResult}
          />
          <EmailPreview error={error} loading={loading} result={result} />
        </div>
      </section>
    </main>
  );
}

const styles = {
  page: {
    minHeight: "100vh",
    margin: 0,
    padding: "32px 20px",
    background:
      "linear-gradient(135deg, rgb(243, 248, 255) 0%, rgb(255, 250, 245) 100%)",
    fontFamily: "ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, sans-serif",
    color: "#1f2937",
  },
  shell: {
    maxWidth: "1100px",
    margin: "0 auto",
  },
  header: {
    marginBottom: "24px",
  },
  eyebrow: {
    margin: "0 0 8px",
    fontSize: "12px",
    fontWeight: 700,
    textTransform: "uppercase",
    letterSpacing: "0.08em",
    color: "#2563eb",
  },
  title: {
    margin: 0,
    fontSize: "clamp(2rem, 4vw, 3.5rem)",
    lineHeight: 1.05,
    maxWidth: "760px",
  },
  grid: {
    display: "grid",
    gridTemplateColumns: "repeat(auto-fit, minmax(300px, 1fr))",
    gap: "20px",
    alignItems: "start",
  },
};
