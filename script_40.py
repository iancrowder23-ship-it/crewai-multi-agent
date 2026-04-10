def load_spec_summary() -> str:
    """Load the condensed spec summary."""
    spec_path = Path(__file__).parent / "configs" / "spec_summary.yaml"
    if spec_path.exists():
        return spec_path.read_text(encoding='utf-8')
    return "Spec summary not found"