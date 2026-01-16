meme_dict = {
    "LOL": "komik bir şeye verilen cevap",
    "CRINGE": "garip ya da utandırıcı bir şey",
    "ROFL": "bir şakaya karşılık verilen cevap",
    "SHEESH": "onaylamamak",
    "CREEPY": "korkunç",
    "AGGRO": "agresifleşmek / sinirlenmek"
}

print("Modern kelimeler sözlük uygulamasına hoş geldiniz")

for i in range(5):
    word = input("Anlamadığınız bir kelime yazın: ")
    word = word.upper()

    if word in meme_dict.keys():
        print("Anlamı:", meme_dict[word])
    else:
        print("Bu kelimeyi henüz bilmiyorum. Sözlüğe eklemem gerek! :)")
    
    
    
