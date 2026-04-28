const API_BASE_URL = import.meta.env.VITE_API_URL || "/api";

export async function generateEmailDraft(message, tone, recipient) {
  const response = await fetch(`${API_BASE_URL}/generate`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ message, tone, recipient }),
  });

  if (!response.ok) {
    let detail = `Backend request failed (${response.status})`;

    try {
      const contentType = response.headers.get("content-type") || "";

      if (contentType.includes("application/json")) {
        const errorPayload = await response.json();
        detail = errorPayload.detail || detail;
      } else {
        const errorText = await response.text();
        if (errorText.trim()) {
          detail = `${detail}: ${errorText.trim()}`;
        }
      }
    } catch {
      // Ignore parsing errors and keep the fallback message.
    }

    throw new Error(detail);
  }

  return response.json();
}
