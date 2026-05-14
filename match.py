# getting a list of someone's subreddits
my_subs = ["AskReddit", "technology", "history", "books", "anime", "gaming", "buildapc", "programming", "webdev", "dataisbeautiful", "interestingasfuck", "natureisfuckinglit", "space", "DIY", "lifehacks", "selfimprovement", "fitness", "cooking", "travel", "solotravel", "personalfinance", "investing", "startups", "Entrepreneur", "Art", "photography", "design", "fashion", "streetwear", "relationships"]
their_subs = ["todayilearned", "explainlikeimfive", "science", "futurology", "worldnews", "news", "philosophy", "writing", "movies", "television", "manga", "pcgaming", "mechanicalkeyboards", "learnprogramming", "mildlyinteresting", "Damnthatsinteresting", "natureisfuckinglit", "space", "GetMotivated", "nutrition", "food", "travel", "personalfinance", "cryptocurrency", "startups", "Entrepreneur", "Art", "photography", "design", "relationships"]

# making a function?
def match_score(list_a, list_b):

# an empty list; to be populated with mutual subs
    shared = []
    combined_subs = set(list_a + list_b) 

    if len(combined_subs) == 0:
        return 0, []
    
    # a loop; indents mean it's part of the loop
    for sub in list_a:
         if sub in list_b:
            shared.append(sub)
    # .append() adds the sub to the empty list "shared"

    # calculating how compatible they are based on their total interests
    score = (len(shared) / len(combined_subs))*100
    return score, shared

# this IF makes sure that it doesn't run when imported
if __name__ == "__main__":
    my_subs = ["AskReddit", "technology", ...]
    their_subs = ["todayilearned", ...]
    
    score, shared = match_score(my_subs, their_subs)

    # print() makes something appear in the terminal
    # len() counts how many are in a list
    print("Shared subreddits:", shared)
    print("Number of shared:", len(shared))
    print("Match score", round(score, 1))
    # round() to clean up the decimal points, in this case to the 1st decimal