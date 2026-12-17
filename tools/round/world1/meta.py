def M(artist,reg,mreg,fame,form,med,tr=None,**k):
    d=dict(artist=artist,reg=reg,mreg=mreg,fame=fame,form=form,med=med,**k)
    if tr: d['tr']=tr
    return d
NE='Near East & South Asia'; AO='Africa, Oceania & Indigenous Americas'
CENT='The book gives no date for the poet; the century on the label is the standard reference date, not taken from this edition.'
SRC={74883:"Poems from the Divan of Hafiz, translated by Gertrude Lowthian Bell (London: William Heinemann, 1897)",
 60471:"The Bustān of Sadi, translated by A. Hart Edwards (London: John Murray, Wisdom of the East, 1911)",
 17711:"Hindustani Lyrics, rendered from the Urdu by Inayat Khan and Jessie Duncan Westbrook (London: The Sufi Publishing Society, 1919)",
 37985:"Reynold A. Nicholson, A Literary History of the Arabs (London: T. Fisher Unwin, 1907)",
 56464:"Turkish Literature, with the Ottoman Poems translated by E. J. W. Gibb (New York: The Colonial Press, 1901)",
 54036:"Armenian Legends and Poems, compiled by Zabelle C. Boyajian (London: J. M. Dent, 1916)",
 61386:"Post-Biblical Hebrew Literature: An Anthology, translated by B. Halper (Philadelphia: The Jewish Publication Society of America, 1921)",
 38174:"Vidyāpati: Bangīya Padābali, Songs of the Love of Rādhā and Krishna, translated by Ananda Coomaraswamy and Arun Sen (London: The Old Bourne Press, 1915)",
 15932:"E. A. Wallis Budge, The Literature of the Ancient Egyptians (London: J. M. Dent, 1914)",
 20299:"Nathaniel B. Emerson, Unwritten Literature of Hawaii: The Sacred Songs of the Hula (Washington: Bureau of American Ethnology, 1909)"}
HAF=M('Hafez of Shiraz','Persia (Shiraz)',NE,70,'Poem','Ghazal','Gertrude Bell',y=1370,date='14th century; translated 1897',tags='hafiz persian poetry sufi divan ghazal iran')
SAD=M('Saadi Shirazi','Persia (Shiraz)',NE,65,'Prose','Fable','A. Hart Edwards',y=1257,date='13th century; translated 1911',tags='sadi sa’di saadi persian poetry sufi bustan orchard iran parable',ex=CENT)
GHA=M('Mirza Ghalib','India (Delhi)',NE,65,'Poem','Ghazal','Inayat Khan and Jessie Duncan Westbrook',y=1850,date='19th century; translated 1919',tags='urdu poetry ghazal mughal delhi ghalib',ex=CENT)
ZAF=M('Bahadur Shah Zafar','India (Delhi)',NE,55,'Poem','Ghazal','Inayat Khan and Jessie Duncan Westbrook',y=1850,date='19th century; translated 1919',tags='urdu poetry ghazal last mughal emperor delhi',ex=CENT)
DARD=M('Khwaja Mir Dard','India (Delhi)',NE,45,'Poem','Fragment','Inayat Khan and Jessie Duncan Westbrook',y=1760,date='18th century; translated 1919',tags='urdu poetry sufi delhi',ex=CENT)
SHA=M('Al-Shanfarā','Arabia',NE,55,'Poem','Qasida','Reynold A. Nicholson',y=550,date='6th century; translated 1907',tags='arabic poetry pre-islamic outlaw brigand desert jahiliyya lamiyyat al-arab',ex=CENT)
TAA=M('Attributed to Ta’abbaṭa Sharran','Arabia',NE,50,'Poem','Song of vengeance','Reynold A. Nicholson',y=550,date='6th century; translated 1907',tags='arabic poetry pre-islamic blood revenge desert jahiliyya',ex=CENT+' Nicholson says the song is usually attributed to Ta’abbaṭa Sharran, though some call it a forgery by Khalaf al-Aḥmar.')
BAQ=M('Bāqī','Ottoman Empire (Constantinople)',NE,50,'Poem','Gazel','E. J. W. Gibb',y=1580,date='16th century; translated 1882',tags='ottoman poetry turkish poetry divan istanbul',ex=CENT+' Gibb’s Ottoman Poems first appeared in 1882; the text here is the 1901 reprint.')
MIH=M('Mihrī Khātūn','Ottoman Empire (Amasya)',NE,45,'Poem','Gazel','E. J. W. Gibb',y=1490,date='15th century; translated 1882',tags='ottoman poetry turkish poetry woman poet divan',ex=CENT+' Gibb’s Ottoman Poems first appeared in 1882; the text here is the 1901 reprint.')
ZEY=M('Zeyneb Khātūn','Ottoman Empire',NE,40,'Poem','Gazel','E. J. W. Gibb',y=1470,date='15th century; translated 1882',tags='ottoman poetry turkish poetry woman poet divan',ex=CENT+' Gibb’s Ottoman Poems first appeared in 1882; the text here is the 1901 reprint.')
BOY='Zabelle C. Boyajian'; BOYX='The book’s index of first lines names Z. C. Boyajian as the translator.'
TOU=M('Bedros Tourian','Armenia / Constantinople',NE,50,'Poem','Lyric',BOY,y=1871,date='before 1872; translated 1916',tags='armenian poetry death tuberculosis young poet',ex=BOYX+' The book gives Tourian’s dates as 1852–1872.')
TUM=M('Hovhannes Toumanian','Armenia',NE,50,'Poem','Lyric',BOY,y=1900,date='before 1916; translated 1916',tags='armenian poetry exile crane groong',ex=BOYX)
KOU=M('Nahapet Kouchak','Armenia',NE,45,'Poem','Love song',BOY,y=1450,date='15th century; translated 1916',tags='armenian poetry love night hairen',ex=BOYX+' The book gives the poet as N. Kouchak, fifteenth century, though its essay calls him a poet of the seventeenth.')
HAL=M('Judah Halevi','Spain (Toledo) / at sea',NE,60,'Prose','Poem in prose translation','B. Halper',y=1140,date='12th century; translated 1921',tags='hebrew poetry yehuda halevi medieval spain sea voyage jewish pilgrimage storm',ex='Halper’s headnote: born at Toledo in the last quarter of the eleventh century, died in the Orient in the middle of the twelfth.')
GAB=M('Solomon ibn Gabirol','Spain (Saragossa)',NE,55,'Prose','Poem in prose translation','B. Halper',y=1045,date='11th century; translated 1921',tags='hebrew poetry medieval spain wisdom jewish philosopher',ex='Halper’s headnote: born at Malaga about 1021, died at Valencia about 1058.')
VID=M('Vidyāpati','India (Mithila)',NE,50,'Poem','Song','Ananda Coomaraswamy and Arun Sen',y=1400,date='15th century; translated 1915',tags='maithili bengali vaishnava poetry radha krishna love song padavali',ex=CENT)
EGY=M('Maker unknown (Egyptian, Middle Kingdom)','Egypt',AO,55,'Prose','Papyrus','E. A. Wallis Budge',y=-1900,date='Middle Kingdom; translated 1914',tags='ancient egypt papyrus dispute between a man and his ba soul death wisdom literature',ex='The date on the label is the standard one for the papyrus, not taken from this edition. Words in square brackets are Budge’s.')
HAW=M('Hawaiian tradition','Hawaii',AO,50,'Poem','Oli (chant)','Nathaniel B. Emerson',y=1800,date='Traditional; translated 1909',tags='hawaiian chant mele hula polynesia pacific oral tradition')
