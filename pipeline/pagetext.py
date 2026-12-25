"""The heading ids and description limits that lint_page.py checks."""
import re
import unicodedata

MAX_DESC = {'en': 110, 'zh-tw': 70, 'zh-cn': 70, 'ja': 70, 'ko': 90}


def slug(text):
    """The heading id github-slugger gives (the slugger of @astrojs/markdown-satteri): lower case,
    every character but letters, marks, numbers, connector punctuation, '-' and ' ' removed,
    spaces to '-'."""
    out = []
    for ch in text.lower():
        cat = unicodedata.category(ch)
        if ch in '- ' or cat[0] in 'LMN' or cat == 'Pc':
            out.append(ch)
    return ''.join(out).replace(' ', '-')


class Slugger:
    """Heading ids of one page, a repeated id numbered as github-slugger numbers it."""

    def __init__(self):
        self.seen = {}

    def __call__(self, heading_md):
        text = unesc_inline(heading_md)
        base = slug(text)
        result = base
        while result in self.seen:
            self.seen[base] += 1
            result = f'{base}-{self.seen[base]}'
        self.seen[result] = 0
        return result


def unesc_inline(s):
    """The text of a Markdown heading: links reduced to their text, escapes dropped."""
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    return re.sub(r'\\([!-/:-@\[-`{-~])', r'\1', s)


def headings(body):
    """(level, text, id) for every ATX heading of a page body, ids as the build gives them."""
    sl, out, fence = Slugger(), [], False
    for line in body.split('\n'):
        if line.startswith('```'):
            fence = not fence
        if fence:
            continue
        m = re.match(r'(#{1,6}) (.*)$', line)
        if m:
            out.append((len(m.group(1)), m.group(2), sl(m.group(2))))
    return out
