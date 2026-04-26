def calculate_love_score(name1, name2):
    combined_names = name1 + name2
    print(combined_names)
    lower_names = combined_names.lower()
    print(lower_names)

    t = lower_names.count("t") # counting "t" character in given name
    print(t) # int
    #print(type(t))
    r = lower_names.count("r") # counting "r" character in given name
    print(r)
    u = lower_names.count("u") # counting "u" character in given name
    print(u)
    e = lower_names.count("e") # counting "e" character in given name
    print(e)

    first_digit = t + r + u + e

    l = lower_names.count("l") # counting "l" character in given name
    print(l)
    o = lower_names.count("o") # counting "o" character in given name
    print(o)
    v = lower_names.count("v") # counting "v" character in given name
    print(v)
    e = lower_names.count("e") # counting "e" character in given name
    print(e)

    second_digit = l + o + v + e

    score = int(str(first_digit) + str(second_digit))
    print(score)


calculate_love_score(name2="Tejas Sharma", name1="Rahul Sharma")
