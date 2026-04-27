export default function EmailPreview({ error, loading, result }) {
  return (
    <section style={styles.card}>
      <div style={styles.metaRow}>
        <div>
          <p style={styles.metaLabel}>Intent</p>
          <p style={styles.metaValue}>{result.intent || "Waiting for input"}</p>
        </div>
        <div>
          <p style={styles.metaLabel}>Tone</p>
          <p style={styles.metaValue}>{result.tone || "Not selected"}</p>
        </div>
      </div>

      <div style={styles.previewArea}>
        {loading ? (
          <p style={styles.placeholder}>Generating your draft...</p>
        ) : error ? (
          <p style={styles.error}>{error}</p>
        ) : result.draft ? (
          <p style={styles.draft}>{result.draft}</p>
        ) : (
          <p style={styles.placeholder}>
            Your generated email will appear here.
          </p>
        )}
      </div>
    </section>
  );
}

const styles = {
  card: {
    display: "grid",
    gap: "20px",
    padding: "24px",
    minHeight: "360px",
    backgroundColor: "#fffdf8",
    border: "1px solid #eadfce",
    borderRadius: "8px",
    boxShadow: "0 18px 40px rgba(120, 53, 15, 0.08)",
  },
  metaRow: {
    display: "grid",
    gridTemplateColumns: "repeat(2, minmax(0, 1fr))",
    gap: "16px",
  },
  metaLabel: {
    margin: "0 0 4px",
    fontSize: "12px",
    fontWeight: 700,
    textTransform: "uppercase",
    color: "#9a3412",
  },
  metaValue: {
    margin: 0,
    fontSize: "16px",
    fontWeight: 600,
    color: "#431407",
  },
  previewArea: {
    padding: "18px",
    minHeight: "220px",
    borderRadius: "8px",
    backgroundColor: "#ffffff",
    border: "1px solid #f1e2d0",
  },
  draft: {
    margin: 0,
    whiteSpace: "pre-wrap",
    lineHeight: 1.7,
  },
  placeholder: {
    margin: 0,
    color: "#64748b",
    lineHeight: 1.6,
  },
  error: {
    margin: 0,
    color: "#b91c1c",
    lineHeight: 1.6,
  },
};
