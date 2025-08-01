import requests
def get_random_joke():

    """Fetch a Random Joke from the Official Joke API"""

    url = "https://official-joke-api.appspot.com/random_joke"

    response = requests.get(url)

    if response.status_code == 200:
        print(f"Full JSON response = {response.json()}")


        joke_data = response.json()

        return f"{joke_data['setup']}" + f"{joke_data['punchline']}"
    else:
        print("Failed to retrieve joke")

def main():

    print("Welcome to the Random Joke Generator!")

    while True:
        user_input = input("Press Enter to get a new joke, or type 'q'/'exit' to quit: ").strip().lower()


        if user_input in ("q", "exit"):
            print("Goodbye!")

            break

        joke = get_random_joke()

        print(joke)

if __name__ == "__main__":
    main()

    