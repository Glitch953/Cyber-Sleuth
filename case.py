# The story. Spoilers below!
INTRO = """CASE 07: THE BLUE FALCON
The museum's falcon statue was swapped for a fake on Friday, around 23:00.
You are searching the computer of Sami, the night guard.
Other names: Lina (restorer), Omar (director). Type help to start."""

FILES = {
    "mail/bank.txt": "Final warning: your loan payment is 2 months late.",
    "mail/omar.txt": "Sami, the insurance visit is Monday. Make sure the falcon "
                     "case is clean. - Omar",
    "mail/lina.txt": "You look exhausted. Go see that doctor on Friday night, "
                     "I'll cover your round. Just leave your desk unlocked. - Lina",
    "docs/clinic_receipt.txt": "City Clinic. Patient: Sami. Friday 22:40 - 23:55.",
    "docs/todo.txt": "buy food for Biscuit\nchange my password (still pet + year!)",
    "photos/captions.txt": "Biscuit's first day home! March 2021\n"
                           "Omar's retirement fund joke, 2019",
    ".trash/draft.txt": "Lina, the door log says someone used a card at 23:14. "
                        "I saved a copy in private. Was it you?",
    "private/door_log.txt": "FRI 22:31 SAMI out\nFRI 23:14 LINA in (vault)\n"
                            "FRI 23:29 LINA out, bag: 1 large",
}
LOCKED = "private"
PASSWORD = "biscuit2021"
PROOF = "private/door_log.txt"
CULPRIT = "lina"
HINTS = [
    "Some folders are hidden. Try: ls -a",
    "The deleted draft mentions a locked folder.",
    "The password is a pet's name and a year. Check docs and photos.",
    "Read the door log, then use accuse.",
]
