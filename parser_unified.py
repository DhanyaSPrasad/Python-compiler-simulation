import ply.yacc as yacc
from lexer_unified import tokens

#p is a list-like object that holds the tokens matched by the rule.


def p_start(p):
    '''start : statement                                            
             | start statement'''
    pass

# String initialization rules
def p_statement_string_init(p):
    'statement : ID EQUAL STRING'
    print(f"[OK] Valid: {p[1]} = \"{p[3]}\" - String initialization")

# String method rules - upper()
def p_statement_string_upper(p):
    'statement : STRING DOT UPPER LPAREN RPAREN'
    print(f"[OK] Valid: \"{p[1]}\".upper() - Converts string to uppercase")

def p_statement_upper(p):
    'statement : ID DOT UPPER LPAREN RPAREN'
    # Check if it's a reserved keyword
    if p[1] in ['if', 'else', 'while', 'for', 'break', 'continue', 'return', 'def',
                'class', 'import', 'from', 'as', 'pass', 'in', 'not', 'and', 'or',
                'True', 'False', 'None']:
        print(f"[ERROR] Reserved keyword '{p[1]}' cannot be used as variable name")
        parser.success = False
        return
    print(f"[OK] Valid: {p[1]}.upper() - Converts string to uppercase")

# String method rules - replace() 
def p_statement_string_replace_2(p):
    'statement : STRING DOT REPLACE LPAREN STRING COMMA STRING RPAREN'
    print(f"[OK] Valid: \"{p[1]}\".replace('{p[5]}', '{p[7]}') - Replaces all occurrences")

def p_statement_string_replace_3(p):
    'statement : STRING DOT REPLACE LPAREN STRING COMMA STRING COMMA NUMBER RPAREN'
    print(f"[OK] Valid: \"{p[1]}\".replace('{p[5]}', '{p[7]}', {p[9]}) - Replaces with max count")

def p_statement_replace_2(p):
    'statement : ID DOT REPLACE LPAREN STRING COMMA STRING RPAREN'
    print(f"[OK] Valid: {p[1]}.replace('{p[5]}', '{p[7]}') - Replaces all occurrences")

def p_statement_replace_3(p):
    'statement : ID DOT REPLACE LPAREN STRING COMMA STRING COMMA NUMBER RPAREN'
    print(f"[OK] Valid: {p[1]}.replace('{p[5]}', '{p[7]}', {p[9]}) - Replaces with max count")

# String method rules - split() 
def p_statement_string_split_1(p):
    'statement : STRING DOT SPLIT LPAREN delimiter RPAREN'
    print(f"[OK] Valid: \"{p[1]}\".split({p[5]}) - Splits string")

def p_statement_string_split_2(p):
    'statement : STRING DOT SPLIT LPAREN delimiter COMMA NUMBER RPAREN'
    print(f"[OK] Valid: \"{p[1]}\".split({p[5]}, {p[7]}) - Splits string with max count")

def p_statement_split_1(p):
    'statement : ID DOT SPLIT LPAREN delimiter RPAREN'
    print(f"[OK] Valid: {p[1]}.split({p[5]}) - Splits string")

def p_statement_split_2(p):
    'statement : ID DOT SPLIT LPAREN delimiter COMMA NUMBER RPAREN'
    print(f"[OK] Valid: {p[1]}.split({p[5]}, {p[7]}) - Splits string with max count")

def p_delimiter(p):
    '''delimiter : STRING
                 | ID
                 | empty'''
    pass

def p_empty(p):
    'empty :'
    pass

# String method rules - startswith() 
def p_statement_string_startswith_1(p):
    'statement : STRING DOT STARTSWITH LPAREN prefix RPAREN'
    print(f"[OK] Valid: \"{p[1]}\".startswith({p[5]}) - Checks if string starts with prefix")

def p_statement_string_startswith_2(p):
    'statement : STRING DOT STARTSWITH LPAREN prefix COMMA NUMBER RPAREN'
    print(f"[OK] Valid: \"{p[1]}\".startswith({p[5]}, {p[7]}) - Checks if string starts with prefix at position")

def p_statement_string_startswith_3(p):
    'statement : STRING DOT STARTSWITH LPAREN prefix COMMA NUMBER COMMA NUMBER RPAREN'
    print(f"[OK] Valid: \"{p[1]}\".startswith({p[5]}, {p[7]}, {p[9]}) - Checks if string starts with prefix in range")

def p_statement_startswith_1(p):
    'statement : ID DOT STARTSWITH LPAREN prefix RPAREN'
    print(f"[OK] Valid: {p[1]}.startswith({p[5]}) - Checks if string starts with prefix")

def p_statement_startswith_2(p):
    'statement : ID DOT STARTSWITH LPAREN prefix COMMA NUMBER RPAREN'
    print(f"[OK] Valid: {p[1]}.startswith({p[5]}, {p[7]}) - Checks if string starts with prefix at position")

def p_statement_startswith_3(p):
    'statement : ID DOT STARTSWITH LPAREN prefix COMMA NUMBER COMMA NUMBER RPAREN'
    print(f"[OK] Valid: {p[1]}.startswith({p[5]}, {p[7]}, {p[9]}) - Checks if string starts with prefix in range")

def p_prefix(p):
    '''prefix : STRING 
              | LPAREN string_list RPAREN'''
    pass

def p_string_list(p):
    '''string_list : STRING
                   | string_list COMMA STRING'''
    pass

def p_error(p):
    #- If p is not None: it means the parser saw a token it couldn’t use.
    #- If p is None: it means the parser hit end of input unexpectedly (e.g., incomplete expression).

    if p:
        # Check if it's a reserved keyword
        reserved_keywords = ['if', 'else', 'while', 'for', 'break', 'continue', 'return', 'def', 
                           'class', 'import', 'from', 'as', 'pass', 'in', 'not', 'and', 'or',
                           'True', 'False', 'None']
        if p.type in ['IF', 'ELSE', 'WHILE', 'FOR', 'BREAK', 'CONTINUE', 'RETURN', 'DEF',
                      'CLASS', 'IMPORT', 'FROM', 'AS', 'PASS', 'IN', 'NOT', 'AND', 'OR',
                      'TRUE', 'FALSE', 'NONE']:
            print(f"[ERROR] Reserved keyword '{p.value}' cannot be used as an identifier")
            print(f"  Python reserved keywords like '{p.value}' are not allowed as variable names")
        else:
            print(f"[ERROR] Syntax Error: Unexpected '{p.value}' at position {p.lexpos}")
            print(f"  Expected: valid Python string operation")
    else:
        print("[ERROR] Syntax Error: Unexpected end of input")
    parser.success = False

# Build the parser
parser = yacc.yacc()
#parser.success = True
