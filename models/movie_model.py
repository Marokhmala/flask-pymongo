from config import movies_collection


def get_movies():
    return list(movies_collection.find())


def get_count():
    return movies_collection.count_documents({})


def get_average_duration():

    result = movies_collection.aggregate([
        {
            "$group": {
                "_id": None,
                "avg": {
                    "$avg": "$duration"
                }
            }
        }
    ])

    return round(list(result)[0]["avg"], 2)