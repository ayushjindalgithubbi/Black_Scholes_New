"""Streamlit-aware settings access (adds st.secrets to the plain config lookup)."""
import streamlit as st

from modules.config import api_key_source, get_setting


def _secrets():
    try:
        return st.secrets
    except Exception:
        return None


def anthropic_api_key() -> str | None:
    return get_setting("ANTHROPIC_API_KEY", _secrets())


def anthropic_api_key_source() -> str:
    """'environment', 'secrets' or 'missing'. Describes where the key came from, never the key."""
    return api_key_source(_secrets())


def anthropic_model() -> str | None:
    return get_setting("ANTHROPIC_MODEL", _secrets())


def chart_renderer() -> str:
    """'smooth' (default) or 'native', which uses Streamlit's own Plotly element."""
    return "native" if (get_setting("CHART_RENDERER", _secrets()) or "").lower() == "native" else "smooth"
