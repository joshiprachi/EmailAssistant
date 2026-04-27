import app.workflow.pipeline as pipeline_module


def test_run_pipeline_executes_graph_in_order(monkeypatch):
    call_order = []

    def fake_detect_intent(context):
        call_order.append(("intent", context))
        return "follow-up"

    def fake_generate_draft(context, tone_instruction, recipient):
        call_order.append(("draft", context, tone_instruction, recipient))
        return "Draft signed [Your Name]"

    def fake_load_memory():
        call_order.append(("memory",))
        return {"name": "Prachi"}

    def fake_review_email(draft):
        call_order.append(("review", draft))
        return f"Reviewed: {draft}"

    monkeypatch.setattr(pipeline_module, "detect_intent", fake_detect_intent)
    monkeypatch.setattr(pipeline_module, "generate_draft", fake_generate_draft)
    monkeypatch.setattr(pipeline_module, "load_memory", fake_load_memory)
    monkeypatch.setattr(pipeline_module, "review_email", fake_review_email)

    result = pipeline_module.run_pipeline(
        {
            "message": "Please follow up on the proposal.",
            "tone": "assertive",
            "recipient": "Client",
        }
    )

    assert result == {
        "draft": "Reviewed: Draft signed Prachi",
        "tone": "assertive",
        "intent": "follow-up",
    }
    assert call_order == [
        ("intent", "Please follow up on the proposal."),
        (
            "draft",
            "Please follow up on the proposal.",
            "Use direct, confident, and concise language.",
            "Client",
        ),
        ("memory",),
        ("review", "Draft signed Prachi"),
    ]


def test_parse_node_normalizes_invalid_tone_to_formal():
    parsed_state = pipeline_module.parse_node(
        {
            "message": "Need an update email.",
            "tone": "playful",
            "recipient": "Team",
        }
    )

    assert parsed_state == {
        "message": "Need an update email.",
        "tone": "formal",
        "recipient": "Team",
        "context": "Need an update email.",
    }
