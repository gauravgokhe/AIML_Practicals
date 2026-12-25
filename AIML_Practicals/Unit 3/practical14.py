#Using rule based systems recommend the courses based on interest
courses = {
    "Machine Learning" : ({"ai", "data"}, ["Python"]),
    "Deep Learning" : ({"ai", "data"}, ["Machine Learning"]),
    "Cyber Security" : ({"security", "networks"}, ["Networks"]),
    "Web Development" : ({"web", "design"}, ["Python"]),
    "Data Visualization" : ({"data", "design"}, ["Python"]),
}

#-----Inference-----

def advise(interests, compeleted):
    results = []                              #(match count, course) pairs
    for course, (topics, prereqs) in courses.items():
        if course in compeleted:              # Rule 1: already taken -> skip
            continue

        if not all(p in compeleted for p in prereqs):   #Rule
            continue

        matches = topics & set(interests)
        if matches:
            results.append((len(matches), course))

    results.sort(reverse=True)
    return [course for count, course in results]


print("Aisha :", advise(["ai", "data"], ["Python"]))
print("Gopal :", advise(["ai", "cyber"], ["Python"]))