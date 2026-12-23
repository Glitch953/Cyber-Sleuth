import case

HELP = """ls [-a]          list files        cd <folder> / cd ..
cat <file>       read a file       grep <word>   search all files
unlock <pass>    open locked       hint          get help (costs points)
accuse <name>    solve the case    quit          leave"""


class Game:
    def __init__(self):
        self.cwd = ""
        self.unlocked = False
        self.seen = set()
        self.hints = 0
        self.wrong = 0
        self.over = False

    def score(self):
        return max(0, 100 - 10 * self.hints - 25 * self.wrong)

    def visible(self):
        return [p for p in case.FILES
                if self.unlocked or not p.startswith(case.LOCKED + "/")]

    def run(self, line):
        """Take one command, return the text to show."""
        parts = line.strip().split(maxsplit=1)
        if not parts:
            return ""
        command, arg = parts[0].lower(), parts[1].strip() if len(parts) > 1 else ""
        action = getattr(self, "do_" + command, None)
        return action(arg) if action else "unknown command, type help"

    def do_help(self, arg):
        return HELP

    def do_ls(self, arg):
        if self.cwd:
            prefix = self.cwd + "/"
            return "  ".join(p[len(prefix):] for p in case.FILES
                             if p.startswith(prefix))
        folders = dict.fromkeys(p.split("/")[0] for p in case.FILES)
        return "  ".join(f + "/" for f in folders
                         if arg == "-a" or not f.startswith("."))

    def do_cd(self, arg):
        name = arg.strip("/")
        if name in ("", ".."):
            self.cwd = ""
        elif not any(p.startswith(name + "/") for p in case.FILES):
            return "no such folder"
        elif name == case.LOCKED and not self.unlocked:
            return "locked. use: unlock <password>"
        else:
            self.cwd = name
        return ""

    def do_cat(self, arg):
        path = f"{self.cwd}/{arg}" if self.cwd and "/" not in arg else arg
        if path not in case.FILES:
            return "no such file"
        if path not in self.visible():
            return "locked"
        self.seen.add(path)
        return case.FILES[path]

    def do_grep(self, arg):
        if not arg:
            return "grep what?"
        hits = [f"{p}: {line}" for p in self.visible()
                for line in case.FILES[p].splitlines()
                if arg.lower() in line.lower()]
        return "\n".join(hits) or "nothing found"

    def do_unlock(self, arg):
        if arg.lower() != case.PASSWORD:
            return "wrong password"
        self.unlocked = True
        return "private/ is open"

    def do_hint(self, arg):
        text = case.HINTS[min(self.hints, len(case.HINTS) - 1)]
        self.hints += 1
        return text

    def do_accuse(self, arg):
        name = arg.lower()
        if name not in ("sami", "lina", "omar"):
            return "accuse sami, lina or omar"
        if case.PROOF not in self.seen:
            return "you have no proof yet. keep digging"
        if name != case.CULPRIT:
            self.wrong += 1
            return "the evidence says otherwise"
        self.over = True
        return f"CASE CLOSED! It was Lina. Score: {self.score()}/100"
