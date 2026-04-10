def _run(self, content: str, base_path: str = "outputs") -> str:
        """
        Parse content and write files to disk.
        
        Args:
            content: Formatted content with file markers
            base_path: Base directory for output
        
        Returns:
            Summary of files created
        """
        # Multiple patterns to catch different formats
        patterns = [
            # Standard: === FILE: path === ... === END FILE ===
            r'===\s*FILE:\s*([^\s=]+)\s*===\s*(.*?)\s*===\s*END\s*FILE\s*===',
            # Missing leading ===: FILE: path === ... === END FILE ===
            r'(?:^|\n)\s*FILE:\s*([^\s=]+)\s*===\s*(.*?)\s*===\s*END\s*FILE\s*===',
            # Markdown code blocks: