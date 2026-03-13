import ply.lex as lex

# Define all tokens for all functions
tokens = (
    'ID',
    'STRING',
    'NUMBER',
    'DOT',
    'LPAREN',
    'RPAREN',
    'COMMA',
    'EQUAL',
    # String method keywords
    'UPPER',
    'REPLACE',
    'SPLIT',
    'STARTSWITH',
    # Python reserved keywords
    'IF', 'ELSE', 'WHILE', 'FOR', 'BREAK', 'CONTINUE', 'RETURN', 'DEF', 
    'CLASS', 'IMPORT', 'FROM', 'AS', 'PASS', 'IN', 'NOT', 'AND', 'OR', 
    'TRUE', 'FALSE', 'NONE'
)

# Reserved keywords
reserved = {
    # String method keywords
    'upper': 'UPPER',
    'replace': 'REPLACE',
    'split': 'SPLIT',
    'startswith': 'STARTSWITH',
    # Python reserved keywords
    'if': 'IF',
    'else': 'ELSE',
    'while': 'WHILE',
    'for': 'FOR',
    'break': 'BREAK',
    'continue': 'CONTINUE',
    'return': 'RETURN',
    'def': 'DEF',
    'class': 'CLASS',
    'import': 'IMPORT',
    'from': 'FROM',
    'as': 'AS',
    'pass': 'PASS',
    'in': 'IN',
    'not': 'NOT',
    'and': 'AND',
    'or': 'OR',
    'True': 'TRUE',
    'False': 'FALSE',
    'None': 'NONE'
}

# Token regex patterns

#t_ tells that it is a token rule 

t_DOT       = r'\.'
t_LPAREN    = r'\('
t_RPAREN    = r'\)'
t_COMMA     = r','
t_EQUAL     = r'='

def t_ID(t):
    r'[A-Za-z_][A-Za-z_0-9]*'
    t.type = reserved.get(t.value, 'ID')
    return t

def t_STRING_DOUBLE(t):
    r'"([^\\\n"]|(\\.))*?"'
    # Store the actual string content without quotes
    t.value = t.value[1:-1]
    t.type = 'STRING'
    return t

def t_STRING_SINGLE(t):
    r"'([^\\\n']|(\\.))*?'"
    # Store the actual string content without quotes
    t.value = t.value[1:-1]
    t.type = 'STRING'                                                   #if t.type is not explicitly mentioned by default its type is the name of the funtion
    return t

def t_NUMBER(t):
    r'-?\d+'
    t.value = int(t.value)
    return t

# Ignore whitespace
t_ignore = ' \t'

def t_newline(t):                                                       #Matches one or more newline characters
                                                                        #Updates the line number counter (useful for error reporting)
                                                                        #Doesn't return anything, so no token is created for newlines
    r'\n+'
    t.lexer.lineno += len(t.value)


#trigerred when the input does not match any of the defined tokens
def t_error(t):
    print(f"Illegal character '{t.value[0]}' at position {t.lexer.lexpos}")
    t.lexer.skip(1)                                                    #skips the bad character and continues

# Build the lexer
lexer = lex.lex()
