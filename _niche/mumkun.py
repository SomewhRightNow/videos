import sys; sys.path.insert(0,'/home/user/Filmler/_niche')
import isabet as I,os
I.T='/dev/shm/mumkun'; os.makedirs(I.T,exist_ok=True); I.RAW=I.T+'/ham.jsonl'
I.Q={
'ucak-olay':'how did this plane land|pilot impossible landing true story|plane lost both engines|what happened to flight explained animation|plane lost its roof|aviation disaster avoided one mistake|plane landed with no',
'uzay-imkansiz':'how is this spacecraft still working|nasa fixed from billions of miles|astronaut almost died in space true story|how did they land on|impossible space mission explained|voyager still alive how|apollo mistake nobody noticed',
'okyanus-imkansiz':'how is this possible ocean|bottom of the ocean found impossible|submarine trapped rescue how|how do they build in the middle of the ocean|ocean mystery explained scientists|ship that should have sunk|diver survived impossible',
'dev-muhendislik':'how did they move this building|impossible engineering how did they|how do they lift this giant|building that should not stand|tunnel under the sea how|engineering mistake almost killed|how is this bridge possible',
'imkansiz-nesne':'this should be impossible how did they|how do they get it inside|nobody knows how this was made|how can something so thin|object that cannot exist explained|so how do they make it|impossible to make but they make billions',
'vucut-imkansiz':'the man who cannot|survived what doctors said impossible|human body impossible case explained|the boy who woke up after|woman who remembers every day|man survived without|medical case doctors could not explain',
'yer-imkansiz':'place on earth that should not exist|town where nobody is allowed|why does this lake|river that flows backwards|city underground how do they live|strangest place on earth explained|island that appears and disappears',
'tarih-imkansiz':'how did ancient people build without|how did they do this in 1900|history event that sounds fake but true|the man who did it twice|true story sounds impossible|biggest coincidence in history|how did one man',
'hayatta-kalma':'fell from a plane and survived|buried alive survived true story|trapped for days how he survived|survived the unsurvivable explained|lost in desert survived|stuck in cave rescue explained|how did he survive'}
I.__dict__.update(T=I.T,RAW=I.RAW,Q=I.Q)
{'ara':lambda:[I.ara()], 'kanal':I.kanal,'rapor':I.rapor}[sys.argv[1]]()
