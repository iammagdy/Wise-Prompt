## 2026-06-16 - [Streamlit Mocking Conflict]
**Learning:** Mocking `sys.modules['google'] = MagicMock()` globally in Python breaks subsequent Streamlit imports because Streamlit internally relies on `google.protobuf`.
**Action:** When mocking for `app.py` tests that use both Streamlit and Gemini, either mock `app.genai` directly or mock `sys.modules['google.generativeai']` explicitly without clobbering the top-level `google` namespace.
