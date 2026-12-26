import re
from aqt.utils import showInfo

# escape codes
ESCAPED_BLOCK_MATH_SYMBOL = "</manki-001>"
ESCAPED_INLINE_MATH_SYMBOL = "</manki-002>"

def mankify(text, inline_math_symbol, shorthand_dict) -> str:
    block_math_symbol = inline_math_symbol * 2
    output = escape_everything(text, inline_math_symbol)

    # mankify!
    output = replace_math_chunks(output, shorthand_dict, block_math_symbol, "\\[", "\\]")
    output = replace_math_chunks(output, shorthand_dict, inline_math_symbol, "\\(", "\\)")

    output = unescape_everything(output, inline_math_symbol)
    return output

def math_shorthand(mathjax_code, is_mathjax_mode, replacement_dict):
    if not is_mathjax_mode: return mathjax_code

    for pattern in replacement_dict:
        mathjax_code = mathjax_code.replace(pattern, replacement_dict[pattern])

    return mathjax_code

def escape_everything(text, inline_math_symbol) -> str:
    block_math_symbol = inline_math_symbol * 2

    output = text
    output = output.replace("\\" + block_math_symbol, ESCAPED_BLOCK_MATH_SYMBOL)
    output = output.replace("\\" + inline_math_symbol, ESCAPED_INLINE_MATH_SYMBOL)
    
    return output


def unescape_everything(text, inline_math_symbol) -> str:
    block_math_symbol = inline_math_symbol * 2
    
    output = text
    output = output.replace(ESCAPED_BLOCK_MATH_SYMBOL, block_math_symbol)
    output = output.replace(ESCAPED_INLINE_MATH_SYMBOL, inline_math_symbol)
    
    return output


def replace_math_chunks(text, shorthand_dict, separator, start, end):
    chunks = text.split(separator)
    # replace
    output = ""
    for i, chunk in enumerate(chunks):
        output += math_shorthand(chunk, i % 2 == 1, shorthand_dict)
        if i == len(chunks) - 1: continue

        if i % 2 == 0:
            output += start
        else:
            output += end

    return output