meme_dict = {
            "CRINGE": "Something Wierd And Shameful.",
            "LOL": "Something Very Funny.", 
            "67": "6-7 is an Internet meme and slang term that emerged in 2025 on TikTok Reels. It has no fixed meaning."
            }
word = input("Write An Unknown Word.(CAPITAL LETTERS!): ")
if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("GET OUT!!!!!!")
