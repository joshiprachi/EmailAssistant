const API_BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export async function generateEmailDraft(message, tone, recipient) {
  const response = await fetch(`${API_BASE_URL}/generate`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ message, tone, recipient }),
  });

  if (!response.ok) {
    let detail = "Backend request failed.";

    try {
      const errorPayload = await response.json();
      detail = errorPayload.detail || detail;
    } catch {
      // Ignore JSON parsing errors and keep the fallback message.
    }

    throw new Error(detail);
  }

  return response.json();
}
