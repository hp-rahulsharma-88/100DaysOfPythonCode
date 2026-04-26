capitals = {
    'France': 'Paris',
    'Germany': 'Berlin',
}

travel_log = {
    'France': ['Paris', 'Lille','Dijon'], # list as a value for a Key inside a dictionary
    'Germany':['Berlin','Stuttgart']
}
print(travel_log)
print(travel_log['France'])
print(travel_log['France'][1])
print(travel_log['Germany'][0])

nested_list = ['A', 'B', ['C','D']] # nested list
print(nested_list)
print(nested_list[2])
print(nested_list[2][0])

final_travel_log = {
    'France': {
        "cities_visited": ['Paris', 'Lille','Dijon'],
        "total_visits": 12
    },
    'Germany': {
        "cities_visited": ['Berlin', 'Stuttgart'],
        "total_visits": 8
    }
}

print(final_travel_log['Germany']['cities_visited'][1])