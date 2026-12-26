from aqt import mw
from anki.collection import SearchNode
from aqt.utils import qconnect, showInfo, getFile
from aqt.qt import *

from .mankifier import mankify

CARD_MARKER = "==="
SIDE_MARKER = "---"

def import_manki() -> None:
    paths = getFile(mw, "Select all manki files to import", None,
                    filter="*.manki",
                    multi=True)

    if paths == None: return
    if len(paths) == 0: return

    # read each manki deck file
    for path in paths:
        data_lines = []
        with open(path, "rt") as file:
            data_lines = file.read().splitlines()
            
        parse_manki_file(data_lines[0], data_lines[1:])
    # update menu
    mw.reset()

        
def parse_manki_file(deck_name, data):
    deck_id = mw.col.decks.id(deck_name)

    # clear deck
    search_criteria = mw.col.build_search_string(SearchNode(deck=deck_name))
    card_ids = mw.col.find_cards(search_criteria)

    if card_ids:
        mw.col.remove_notes_by_card(card_ids)

    # identify cards
    front_lines = []
    back_lines = []

    building_front = True

    for i, line in enumerate(data):
        if i == 0: continue

        if line == CARD_MARKER:
            # flush card
            front = "<br>".join(front_lines)
            back = "<br>".join(back_lines)
            mw.col.add_note(parse_manki_card(front, back), deck_id)
            
            building_front = True
            front_lines = []
            back_lines = []
        elif line == SIDE_MARKER:
            # finished making front
            if building_front: building_front = False
            else: raise ValueError("Can't have more than two sides per card.")
        elif building_front:
            front_lines.append(line)
        else:
            back_lines.append(line)

    
def parse_manki_card(front, back):
    note = mw.col.new_note(mw.col.models.by_name("Basic"))
    config = mw.addonManager.getConfig(__name__)
    symbol = config["inline-math-symbol"]
    shorthand = config["replacements"]

    note["Front"] = mankify(front, symbol, shorthand)
    note["Back"] = mankify(back, symbol, shorthand)

    note.tags.append("manki")
    return note

action = QAction("Import Manki decks", mw)
qconnect(action.triggered, import_manki)

mw.form.menuTools.addAction(action)