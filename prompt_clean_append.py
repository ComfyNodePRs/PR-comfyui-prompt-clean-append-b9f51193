class PromptCleanAppend:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "text": ("STRING", {"multiline": True, "default": ""}),
                "remove_terms": ("STRING", {"multiline": True, "default": ""}),
                "append_text": ("STRING", {"multiline": True, "default": ""}),
                "separator": ("STRING", {"default": ", "}),
                "case_sensitive": ("BOOLEAN", {"default": False}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING", "INT")
    RETURN_NAMES = ("text", "removed_terms", "removed_count")
    FUNCTION = "clean_append"
    CATEGORY = "text/prompt"

    def clean_append(self, text, remove_terms, append_text, separator=", ", case_sensitive=False):
        source_tokens = self._split_terms(text)
        terms_to_remove = self._split_terms(remove_terms)
        removal_keys = {
            term if case_sensitive else term.lower()
            for term in terms_to_remove
        }

        kept_tokens = []
        seen_kept = set()
        removed = []

        for token in source_tokens:
            token_key = token if case_sensitive else token.lower()
            if token_key in removal_keys:
                removed.append(token)
                continue

            if token_key not in seen_kept:
                kept_tokens.append(token)
                seen_kept.add(token_key)

        append_tokens = self._split_terms(append_text)
        for token in append_tokens:
            token_key = token if case_sensitive else token.lower()
            if token_key not in seen_kept:
                kept_tokens.append(token)
                seen_kept.add(token_key)

        final_text = separator.join(kept_tokens)
        removed_terms = separator.join(removed)

        return (final_text, removed_terms, len(removed))

    @staticmethod
    def _split_terms(text):
        tokens = []
        for line in str(text).splitlines():
            for token in line.split(","):
                clean_token = token.strip()
                if clean_token:
                    tokens.append(clean_token)
        return tokens


NODE_CLASS_MAPPINGS = {
    "PromptCleanAppend": PromptCleanAppend,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "PromptCleanAppend": "Prompt Clean Append",
}
