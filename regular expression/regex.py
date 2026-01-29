# regular expression is defined as a sequence of characters which are used to search pattern in a string
# re is used for regular expression in python

#some built in functions used in regular expression -

# fullmatch - it returns true if match is found else return false
# search - it returns match object
# findall - it returns list that contains all match
# split - it returns a string has been split
# sub - it is used replace the match


# characters -

# [] - it represents a set of characters
# \ - it represents special sequence #\s \d, \w
# ^ - it represents pattersn present at the beginning of a string
# * - it represents 0 or more occurrence
# + - it represents 1 or more occurrence
# {} - specified number of occurrence of a pattern
# | - it represents this or that character is present

# rules of regular expression

# x = '[abc]' - either a, b, or c
# x = '[^abc]' - either abc
# x = '[a-z]' - lowercase a - z
# x = '[A - z]' - uppercase A - Z
# x = '[a-zA-Z]' - lowercase a - z or uppercase A - Z
# x = '[0 - 9]' - digits 0 - 9
# x = '[a-zA-z0-9]' lowercase, uppercase or digit

# special sequence
# \s - check space
# \d - check digit
# \D - except number
# \W - words

# x = '[abc]*' 0 or more
# x = '[abc]+'  1 or more
# x = '[a]?' a inclued or not included
# x = '[a]{n}' limit
# x = '[a]{n, m}'   n-minimum m-maximum













