# mcps/local_mcp.py

def get_local_person(name):

    persons = {

        "Sudha": {

            "name": "Sudha",

            "linkedin":
            "Software engineer who loves photography and trekking.",

            "instagram":
            "Traveler | Coffee lover | Guitar enthusiast",

            "resume":
            "Participated in dance and painting competitions.",

            "portfolio":
            "Creative designer who enjoys sketching and blogging."
        },

        "Vrinda": {

            "name": "Vrinda",

            "linkedin":
            "AI engineer interested in robotics and gaming.",

            "instagram":
            "Fitness enthusiast and football lover.",

            "resume":
            "Participated in music competitions.",

            "portfolio":
            "Writes tech blogs and enjoys traveling."
        }
    }

    return persons.get(name)