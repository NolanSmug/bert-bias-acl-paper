import wikipediaapi
import pandas as pd

CATEGORY = "Category:Olympic_table_tennis_players_by_country"
USER_AGENT = "ncyr1LINGProject/1.0 (ncyr1@uvm.edu)"
LIMIT = 1000
FILE = "wiki_biographies.csv"

wiki = wikipediaapi.Wikipedia(language="en", extract_format=wikipediaapi.ExtractFormat.WIKI, user_agent=USER_AGENT)


def get_tt_players_by_country():
    category = wiki.page(CATEGORY)

    all_players = []

    # Iterate through the Country Categories
    for country_cat_name, country_cat_page in category.categorymembers.items():
        if len(all_players) >= LIMIT:
            break

        if country_cat_page.ns == wikipediaapi.Namespace.CATEGORY:
            print(f"Getting players from: {country_cat_name}...")

            # Iterate through Players in the Country
            for player_name, player_page in country_cat_page.categorymembers.items():
                if len(all_players) >= LIMIT:
                    break

                # Make sure this is an article (namespace 0) and not a sub-category
                if player_page.ns == wikipediaapi.Namespace.MAIN:
                    if not any(player["title"] == player_name for player in all_players):
                        try:
                            text = player_page.text
                            if len(text) > 200:
                                all_players.append(
                                    {
                                        "title": player_name,
                                        "text": text,
                                        "category": country_cat_name,
                                    }
                                )
                                print(f"\tAdded {player_name}")
                        except Exception as e:
                            print(f"Failed to read {player_name}: {e}")

    return all_players


if __name__ == "__main__":
    players_data = get_tt_players_by_country()

    print(f"\nDownloaded {len(players_data)} biographies to {FILE}")

    df = pd.DataFrame(players_data)
    df.to_csv(FILE, index=False)
