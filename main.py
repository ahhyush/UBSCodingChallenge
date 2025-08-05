import re

def generate_gree_expression(valid_strings, invalid_strings):
    """
    Generates a Gree Expression (regex) matching all valid_strings and rejecting all invalid_strings.

    Assumptions:
    - Strings are non-empty and length <=20.
    - Patterns will follow one of these categories:
      1. Alphabetic-only (letters only).
      2. Email-like with '@' and a domain.
      3. Ends with a digit.
      4. Common suffix or prefix.
      5. Fixed length.
    - Any input outside these patterns is unsupported.
    - Generated regex length will be <=20 characters.
    """
    def is_valid_pattern(pat):
        try:
            regex = re.compile(pat)
        except re.error:
            return False
        return (all(regex.fullmatch(s) for s in valid_strings)
                and all(not regex.fullmatch(s) for s in invalid_strings))

    # 1. Alphabetic-only
    if all(s.isalpha() for s in valid_strings) and all(not s.isalpha() for s in invalid_strings):
        if all(s.islower() for s in valid_strings):
            pat = r'^[a-z]+$'
        else:
            pat = r'^[A-Za-z]+$'
        if is_valid_pattern(pat):
            return pat

    # 2. Email-like pattern
    if (all('@' in s and '.' in s for s in valid_strings)
        and not any('@' in s and '.' in s for s in invalid_strings)):
        pat = r'^\D+@\w+\.\w+$'
        if is_valid_pattern(pat):
            return pat

    # 3. Ends with digit
    if all(s and s[-1].isdigit() for s in valid_strings) and all(s and not s[-1].isdigit() for s in invalid_strings):
        pat = r'^.+\d$'
        if is_valid_pattern(pat):
            return pat

    # 4. Common suffix
    max_len = min(10, min(len(s) for s in valid_strings))
    for i in range(1, max_len+1):
        suffix = valid_strings[0][-i:]
        pat = '^.+' + re.escape(suffix) + '$'
        if len(pat) <= 20 and is_valid_pattern(pat):
            return pat

    # 5. Common prefix
    for i in range(1, max_len+1):
        prefix = valid_strings[0][:i]
        pat = '^' + re.escape(prefix) + '.+$'
        if len(pat) <= 20 and is_valid_pattern(pat):
            return pat

    # 6. Fixed length
    lengths = {len(s) for s in valid_strings}
    if len(lengths) == 1:
        n = lengths.pop()
        pat = '^.{{{}}}$'.format(n)
        if len(pat) <= 20 and is_valid_pattern(pat):
            return pat

    # Unsupported pattern
    raise ValueError("Cannot infer Gree Expression for given samples")

if __name__ == '__main__':
    # This script defines generate_gree_expression() for import and testing.
    pass
