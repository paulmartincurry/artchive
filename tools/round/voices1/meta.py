def M(artist,reg,mreg,fame,form,med,tr=None,**k):
    d=dict(artist=artist,reg=reg,mreg=mreg,fame=fame,form=form,med=med,**k)
    if tr: d['tr']=tr
    return d
EU='Europe'; AMR='Americas'; AO='Africa, Oceania & Indigenous Americas'
SRC={76404:"Isaac Newton, The Mathematical Principles of Natural Philosophy, translated by Andrew Motte (New York: Daniel Adee, 1846)",
 33504:"Isaac Newton, Opticks, the fourth edition (London: William Innys, 1730)",
 46036:"Galileo Galilei, The Sidereal Messenger, translated by Edward Stafford Carlos (London: Rivingtons, 1880)",
 69617:"Marie Curie, Pierre Curie, with the Autobiographical Notes of Marie Curie, translated by Charlotte and Vernon Kellogg (New York: Macmillan, 1923)",
 61622:"Marie Curie, The Discovery of Radium: Address at Vassar College, May 14, 1921 (Poughkeepsie: Vassar College, 1921)",
 75107:"L. F. Menabrea, Sketch of the Analytical Engine Invented by Charles Babbage, with Notes by the Translator, Ada Augusta, Countess of Lovelace (London: Richard and John E. Taylor, 1843)",
 13476:"Nikola Tesla, Experiments with Alternate Currents of High Potential and High Frequency: a lecture delivered before the Institution of Electrical Engineers, London (New York: W. J. Johnston, 1892)",
 63635:"Translation of the Life of Omar ibn Said: Manuscript No. 1, Isaac Bird's handwritten English of Omar ibn Said's Arabic of 1831 (Library of Congress)",
 66908:"Letters of the Late Ignatius Sancho, an African, the third edition (London: J. Nichols, 1784)",
 1452:"Sol T. Plaatje, Native Life in South Africa (London: P. S. King and Son, 1916)",
 'ia_thoughtssentimen00cugo':"Quobna Ottobah Cugoano, Thoughts and Sentiments on the Evil and Wicked Traffic of the Slavery and Commerce of the Human Species (London, 1787)",
 'ia_aimsmethodsoflib01blyd':"Edward W. Blyden, The Aims and Methods of a Liberal Education for Africans: Inaugural Address delivered at Liberia College, 5 January 1881 (Cambridge, Mass.: John Wilson and Son, 1882)",
 'ia_ethiopiaunbounds00hayf':"J. E. Casely Hayford, Ethiopia Unbound: Studies in Race Emancipation (London: C. M. Phillips, 1911)",
 'ia_leo01':"Leo Africanus, The History and Description of Africa, done into English in 1600 by John Pory, edited by Robert Brown (London: Hakluyt Society, 1896), volume III",
 'ia_developmentofrel00breauoft':"James Henry Breasted, Development of Religion and Thought in Ancient Egypt (New York: Charles Scribner's Sons, 1912)",
 'tesla1919':"Nikola Tesla, My Inventions, part III, in The Electrical Experimenter (New York), April 1919"}
SRCID={'ia_thoughtssentimen00cugo':'thoughtssentimen00cugo','ia_aimsmethodsoflib01blyd':'aimsmethodsoflib01blyd','ia_ethiopiaunbounds00hayf':'ethiopiaunbounds00hayf',
 'ia_leo01':'historyanddescr01porygoog','ia_developmentofrel00breauoft':'developmentofrel00breauoft','tesla1919':'my-inventions-and-other-works-jan.-oct.-1919-nikola-tesla'}
NEW=M('Isaac Newton','England (Cambridge)',EU,80,'Aphorism & Treatise','Treatise','Andrew Motte',y=1687,date='1687; translated 1729',tags='science physics laws of motion gravity principia natural philosophy scientist')
OPT=M('Isaac Newton','England (London)',EU,75,'Aphorism & Treatise','Treatise',y=1704,date='1704; fourth edition 1730',tags='science light colour color optics prism opticks scientist')
GAL=M('Galileo Galilei','Italy (Padua)',EU,80,'Aphorism & Treatise','Treatise','Edward Stafford Carlos',y=1610,date='1610; translated 1880',tags='science astronomy telescope moon stars sidereus nuncius starry messenger scientist')
CUR=M('Marie Curie','France (Paris)',EU,80,'Prose','Memoir','Charlotte and Vernon Kellogg',y=1923,date='1923',tags='science radium radioactivity laboratory chemist physicist woman scientist women in science pierre curie')
CUV=M('Marie Curie','United States (Poughkeepsie)',AMR,75,'Oratory & Speech','Speech',y=1921,date='1921',tags='science radium radioactivity pure science woman scientist women in science vassar')
LOV=M('Ada Lovelace','England (London)',EU,80,'Aphorism & Treatise','Notes',y=1843,date='1843',tags='science computing computer programming analytical engine babbage mathematics jacquard loom woman scientist women in science')
TES=M('Nikola Tesla','England (London)',EU,75,'Oratory & Speech','Lecture',y=1892,date='1892',tags='science electricity energy inventor engineer wireless power scientist')
TEM=M('Nikola Tesla','United States (New York)',AMR,75,'Prose','Memoir',y=1919,date='1919',tags='science electricity inventor engineer motor alternating current rotating magnetic field invention idea inspiration scientist')
OMA=M('Omar ibn Said','United States (North Carolina)',AMR,60,'Prose','Memoir','Isaac Bird',y=1831,date='1831',tags='african writer slave narrative enslaved muslim arabic fula futa toro senegal autobiography west africa',ex='Bird’s English is transcribed for Project Gutenberg from the Library of Congress’s images of his manuscript; Omar’s later insertions are shown there in [↑ ] marks, and the text here reads them in place.')
SAN=M('Ignatius Sancho','England (London)',EU,65,'Prose','Letter',y=1766,date='1766; published 1782',tags='african writer black british letters abolition slavery sterne eighteenth century london')
CUG=M('Quobna Ottobah Cugoano','England (London)',EU,60,'Prose','Treatise',y=1787,date='1787',tags='african writer black british abolition slavery slave trade fante ghana kidnapped middle passage eighteenth century',longs=1)
BLY=M('Edward Wilmot Blyden','Liberia (Monrovia)',AO,55,'Oratory & Speech','Speech',y=1881,date='1881',tags='african writer liberia pan-africanism education liberia college speech west africa')
CAS=M('J. E. Casely Hayford','Ghana (Gold Coast)',AO,55,'Prose','Novel',y=1911,date='1911',tags='african writer gold coast ghana pan-africanism ethiopia unbound african novel fante west africa')
PLA=M('Sol Plaatje','South Africa',AO,60,'Prose','History',y=1916,date='1916',tags='african writer south africa natives land act 1913 eviction apartheid tswana orange free state')
LEO=M('Leo Africanus','Morocco (Fez)',AO,60,'Prose','Travel writing','John Pory',y=1526,date='1526; translated 1600',tags='african writer timbuktu tombuto mali books manuscripts scholars learning trade salt gold niger river travel',ex='Pory’s English of 1600 keeps its own spelling (u for v, i for j) as printed in the 1896 edition.')
ATN=M('Attributed to Akhenaten','Egypt (Amarna)',AO,70,'Sacred & Mystic','Hymn','James Henry Breasted',y=-1345,date='About 1350–1335 BCE; translated 1912',tags='ancient egypt hymn to the aten sun god akhenaten amarna monotheism creation psalm 104',ex='The hymn was copied from the tomb of Ay at Amarna; it is given to Akhenaten or his courtiers, so the maker line is an attribution. Words in brackets and parentheses are Breasted’s.')
