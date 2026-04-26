def format_name(f_name, l_name):
    """Takes first name and
    last name and
    formats it for you..."""
    if f_name == "" or l_name == "":
        return "Please enter valid first name and last name"
    f_name = f_name.title()
    l_name = l_name.title()
    # formatted_name = f_name +" "+ l_name
    return f_name +" "+ l_name

Output = format_name(input("Please enter your first name: "), input("Please enter your last name: "))
print(Output)
print(format_name("rAhUL", "SHARMA"))
