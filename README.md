# - manki -
###### or manky, depending on how you feel about it

Manki is an Anki addon to **quicken your ability to make decks for maths.**

In my experience, Anki's UI could get somewhat laggy when creating cards that used MathJax, and it was also a *pain* to write `\mathbb{R}` for the millionth time.
Manki does not use a UI at all for creating cards. Instead, users can create their whole deck in one file and import it into Anki afterwards, removing any latency. Manki also supports customisable shorthands, with the default options being the ones I found most useful for cards about mathematical analysis.

# how to install
1. Open Anki. Navigate to Tools > Addons > View Files. This should open your add-on folder.
2. Download the ZIP file for this repository, and extract it into a folder called "manki".
3. Move this "manki" folder into your add-on folder.
4. Enjoy!

# how to make manki decks
Manki decks are stored in `.manki` files. An example Manki deck file might look like this:
```
Analysis 1 Revision
===
What is the triangle inequality?
---
$ |x + y| \leq |x| + |y| $
===
What is another good example question?
---
Good question. I can't think of any.
===
```
- Line 1 is the deck name
- Line 2 begins the card using `===`
- Line 3 defines the front side of the card. Front sides can also be multi-line.
- Line 4 ends the front side using `---`
- Line 5 defines the back side of the card. Back sides can also be multi-line.
- Line 6 ends the card using `===` and starts a new one.

Notice the file ends with `===` to ensure the last card is also registered. Simple as that!

# how to import manki decks
Once you've made your deck, you can open Anki and open the Tools menu. By pressing Import Manki Decks and choosing all your `.manki` files, you can import all your decks at once!
