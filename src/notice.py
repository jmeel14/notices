ANNOUNCE = True

class Notice:
    def __init__(self, name, titles, colours, enum=None):
        self.alias = name;
        self.colours = {
            "titles": f"\x1b[48;5;{colours['title']}m\x1b[38;5;15m",
            "body": f"\x1b[48;5;{colours["body"]}m\x1b[38;5;15m"
        }
        if(type(enum) == type({})):
            enum[self.alias] = self
            if("longest" in enum):
                if(len(titles["full"]) > enum["longest"]): enum["longest"] = len(titles["full"])
            else: enum["longest"] = len(titles["full"])

        inst_spacer = " " * (enum["longest"] - len(titles["full"]))
        self.titles = { "mini": f"  {titles['mini']}  ", "full": f"{inst_spacer}{titles['full']}:" }

    def hydrate(self, format, data):
        return f"{self.colours['titles']}{self.titles[format]}{self.colours['body']} {data["body"]} \x1b[40;97m"
    
    
NOTICE_LIST = {}

_internal_list = [
    ["generic",  "240", "238", "NOTICE",     "\u2022" ],
    ["success",   "34",  "22", "SUCCESS",    "\u2714" ],
    ["info",      "33",  "25", "INFORMATION","\u0069" ],
    ["warn",     "136",  "58", "WARNING",    "\u26A0" ],
    ["critical", "160",  "88", "ERROR",           "X" ]
]

for ref in _internal_list:
    Notice(
        ref[0],
        {"full": ref[3], "mini": ref[4]},
        {"title": ref[1], "body": ref[2]},
        NOTICE_LIST
    )

if(ANNOUNCE):
    print("".join([
        "\x1b[48;5;34m\x1b[38;5;15m",
        " Note:", "\x1b[48;5;22m\x1b[38;5;15m",
        " The notice library has been loaded for this python project. ",
        "The following is a list of default notice types:\x1b[40;97m"
    ]))
    [print("".join([
        NOTICE_LIST[ntc].colours['titles'],
        NOTICE_LIST[ntc].titles["mini"],
        f"{NOTICE_LIST[ntc].colours['body']} or ",
        f"{NOTICE_LIST[ntc].colours['titles']}{NOTICE_LIST[ntc].titles['full']}",
        f"{NOTICE_LIST[ntc].colours['body']} <Preview body text>\x1b[40;97m"
    ])) for ntc in NOTICE_LIST]
    print("Disable ANNOUNCE in notice.py to stop seeing this message.") # Ignore self-reference, as this message will be seen anywhere.
_internal_list = None

def gen_ntc(ntc_class, ntc_form, ntc_message, ntc_appended):
    print(NOTICE_LIST[ntc_class].hydrate(ntc_form, {"body": ntc_message}))
