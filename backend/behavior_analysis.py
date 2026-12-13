def analyze_behavior(filepath):

    suspicious = False

    score = 0


    if filepath.endswith('.exe'):

        suspicious = True

        score += 50


    return {

        "suspicious": suspicious,

        "score": score

    }