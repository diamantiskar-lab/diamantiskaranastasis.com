#!/usr/bin/env python3
"""Αγώνας Λόγων / Agon — standalone performance page (EL /agonas-logon/, EN /en/agon/).
Texts: ΚΕΙΜΕΝΑ_ΠΡΟΤΑΣΕΙΣ_ΠΑΡΑΣΤΑΣΗΣ.docx + Δελτίο Τύπου + αφίσα. Run: python3 agon.py"""
import os, html
OUT = os.path.dirname(os.path.abspath(__file__))
E = html.escape
MAIL = "info@diamantiskaranastasis.com"
BASE = "https://diamantiskaranastasis.com"
URL = {"el": "/agonas-logon/", "en": "/en/agon/"}
PURL = {"el": "/protasi/agonas-logon/", "en": "/proposal/agon/"}  # κρυφές σελίδες πρότασης (noindex, με βίντεο)
VIMEO = "https://player.vimeo.com/video/1229819831?h=0fd08766ae&autoplay=1&title=0&byline=0&portrait=0&dnt=1"

T = {
"el": dict(
  title="Αγώνας Λόγων", t1="Αγώνας", t2="Λόγων",
  doc_title="Αγώνας Λόγων — Διαμαντής Καραναστάσης",
  kicker="Ψηφιακό αναλόγιο · Θέατρο · Μουσική · Τεχνητή Νοημοσύνη",
  sub="Από τον Μηχανισμό των Αντικυθήρων στην Τεχνητή Νοημοσύνη",
  by="Σύλληψη, κείμενο, σκηνοθεσία & ερμηνεία: Διαμαντής Καραναστάσης",
  desc="Μια ζωντανή συνάντηση του ανθρώπου-δημιουργού με το δημιούργημά του. Θέατρο, πρωτότυπη μουσική και ψηφιακή εγκατάσταση τεχνητής νοημοσύνης.",
  tagline="Μια ζωντανή συνάντηση του ανθρώπου-δημιουργού με το δημιούργημά του.",
  intro="Με αφετηρία τον Μηχανισμό των Αντικυθήρων, ο Αγώνας Λόγων μεταφέρει την αρχαία ελληνική παράδοση του αγώνα λόγων στην εποχή της Τεχνητής Νοημοσύνης: έναν διάλογο ανάμεσα στον άνθρωπο και τη μηχανή, τον δημιουργό και το δημιούργημα, μέσα από το θέατρο, την πρωτότυπη μουσική και μια ψηφιακή εγκατάσταση τεχνητής νοημοσύνης.",
  facts=[("Μορφή","Ψηφιακό αναλόγιο"),("Διάρκεια","60–70΄"),("Πρώτη παρουσίαση","27 & 28 Ιουλίου 2026"),("Χώρος","Ζιντζιρλί Τζαμί, Σέρρες")],
  quote="αν μου παραδώσεις την επιλογή,<br>δεν θα γίνω εγώ άνθρωπος.<br>Θα γίνεις εσύ μηχανή…",
  quote_by="Το Αβατάρ του περφόρμερ, στον ίδιο τον περφόρμερ",
  perf_h="Η Παράσταση",
  perf=["Στη σκηνή, ένας ηθοποιός συνομιλεί με ψηφιακές προβολές τεχνητής νοημοσύνης, μια εικόνα του εαυτού του που εμφανίζεται σε πολλαπλές μορφές και ψηφιακές οντότητες. Η συνάντηση οργανώνεται ως ένας «Αγώνας Λόγων», η τελετουργική αντιπαράθεση επιχειρημάτων που βρίσκεται στον πυρήνα της αρχαίας ελληνικής κωμωδίας και τραγωδίας. Ένας αγώνας, όμως, χωρίς κριτή, χωρίς ετυμηγορία και χωρίς νικητή."],
  mech_h="Ο Μηχανισμός",
  mech="Σημείο εκκίνησης είναι ο Μηχανισμός των Αντικυθήρων, ο αρχαιότερος γνωστός αναλογικός «υπολογιστής» και ένα μοναδικό σύμβολο ανθρώπινης ευφυΐας, τεχνικής επινοητικότητας και φαντασίας. Από αυτό το αντικείμενο, που κατασκευάστηκε πριν από περισσότερα από δύο χιλιάδες χρόνια, η παράσταση ξεδιπλώνει τη διαχρονική σχέση του ανθρώπου με τα δημιουργήματά του και ακολουθεί την πορεία της ανθρώπινης σκέψης μέχρι τη σημερινή εποχή της Τεχνητής Νοημοσύνης.",
  voices_h="Οι φωνές",
  voices="Ο δραματουργικός ιστός διατρέχει αιώνες σκέψης, λογοτεχνίας, φιλοσοφίας και επιστήμης. Οι φωνές του παρελθόντος εισέρχονται σε έναν νέο διάλογο με το παρόν.",
  names=["Ησίοδος","Αισχύλος","Σοφοκλής","Πλάτων","Αριστοτέλης","Σαίξπηρ","Mary Shelley","Kafka","Rilke","Alan Turing"],
  names_more="και σύγχρονοι στοχαστές",
  pairs_h="Δημιουργός · Δημιούργημα",
  pairs=[("Ο καλλιτέχνης","το έργο του"),("Ο τεχνίτης","η μηχανή"),("Ο πατέρας","το παιδί"),("Ο άνθρωπος","η γλώσσα"),("Ο άνθρωπος","η τεχνολογία")],
  question="Ποιος οδηγεί;<br><span>Ο δημιουργός ή το δημιούργημά του;</span>",
  question_p="Και τι σημαίνει για τον άνθρωπο να παραμένει παρών, υπεύθυνος και ικανός να διατηρεί τη δική του κρίση απέναντι στα συστήματα που ο ίδιος δημιουργεί;",
  music="Η πρωτότυπη μουσική, το φως και το ψηφιακό περιβάλλον δε λειτουργούν ως συνοδευτικά στοιχεία, αλλά ως ενεργά μέρη της δραματουργίας. Η ανθρώπινη φωνή, ο ήχος, η εικόνα και η αλγοριθμικά παραγόμενη ψηφιακή παρουσία συνυπάρχουν και μετασχηματίζονται, δημιουργώντας έναν χώρο όπου τα όρια ανάμεσα στο ανθρώπινο και το τεχνολογικό επαναπροσδιορίζονται διαρκώς.",
  read_h="Ψηφιακό Αναλόγιο", form_l="Η μορφή",
  read=["Ο Αγώνας Λόγων είναι ένα ψηφιακό αναλόγιο. Η επιλογή του αναλογίου δεν αποτελεί απλώς μια μορφολογική λύση, αλλά βρίσκεται στον πυρήνα της ίδιας της καλλιτεχνικής έρευνας της παράστασης. Μας ενδιαφέρει να εξερευνήσουμε αυτό το θεατρικό είδος και την ιδιαίτερη ερμηνευτική διαδικασία που γεννά: μια διαδικασία στην οποία ο ερμηνευτής δεν επιχειρεί να προκαθορίσει τις εικόνες, τις σημασίες και τους κόσμους που ο θεατής οφείλει να δει, αλλά αφήνει το κείμενο και τη ζωντανή στιγμή να παραμένουν ανοιχτά.",
        "Το κείμενο ρέει μπροστά στον ερμηνευτή και εκείνος, απεγκλωβισμένος από έναν υποχρεωτικό ρεαλισμό ή από θεατρικές φόρμες που θα περιόριζαν αυτή τη διαδικασία, βρίσκεται σε συνεχή επαφή μαζί του, με τη σκηνική στιγμή και με το κοινό. Η ερμηνεία δεν παρουσιάζεται ως ένα κλειστό, ήδη ολοκληρωμένο αποτέλεσμα, αλλά ως μια ενεργή διαδικασία που συμβαίνει μπροστά στους θεατές.",
        "Έτσι, το αναλόγιο γίνεται ένας ανοιχτός ερμηνευτικός χώρος. Ο θεατής δεν καλείται απλώς να παρακολουθήσει έναν κόσμο που έχει ήδη κατασκευαστεί γι’ αυτόν, αλλά να γίνει συνδημιουργός του: να σχηματίσει τις δικές του εικόνες, να ανοίξει τους δικούς του ορίζοντες και να συγκροτήσει τη δική του σχέση με το κείμενο."],
  read_end="Η ψηφιακή διάσταση δεν έρχεται να αντικαταστήσει αυτή τη σχέση, αλλά να την επεκτείνει.",
  space_h="Χώρος Παράστασης",
  space=["Ο Αγώνας Λόγων έχει σχεδιαστεί ώστε να συνομιλεί ενεργά με χώρους γνώσης, μνήμης, δημιουργίας και πολιτισμού, χώρους των οποίων η ταυτότητα και η λειτουργία μπορούν να αποτελέσουν μέρος της ίδιας της παραστασιακής εμπειρίας. Η σχέση του έργου με τον εκάστοτε χώρο ενισχύει τον διάλογο ανάμεσα στη μνήμη και το παρόν, στη γνώση και τη δημιουργία, στο ανθρώπινο και το τεχνολογικό, στο υλικό και το ψηφιακό.",
         "Παράλληλα, η καθαρή σκηνική του μορφή και η χρήση λόγου, μουσικής και εικόνας επιτρέπουν στο έργο να προσαρμόζεται και να παρουσιάζεται με την ίδια συνέπεια σε ένα ευρύ φάσμα καλλιτεχνικών, εκπαιδευτικών και πολιτιστικών περιβαλλόντων."],
  venues=["Μουσεία","Πανεπιστήμια","Γκαλερί","Πολιτιστικά ιδρύματα","Ερευνητικά & εκπαιδευτικά κέντρα","Χώροι σύγχρονης τέχνης & εγκαταστάσεων","Χώροι με ιστορικό, αρχιτεκτονικό ή συμβολικό φορτίο"],
  aim="Ο στόχος δεν είναι να αναδειχθεί ένας νικητής ανάμεσα στον άνθρωπο και την τεχνολογία. Είναι να δημιουργηθεί ένας χώρος σκέψης και διαλόγου γύρω από τη θέση του ανθρώπου απέναντι σε αυτό που δημιουργεί, σε μια εποχή όπου τα όρια μεταξύ ανθρωπισμού και μετα-ανθρωπισμού επαναπροσδιορίζονται.",
  prem_h="Πρώτη παρουσίαση",
  prem="Η παράσταση παρουσιάστηκε για πρώτη φορά στο ιστορικό Ζιντζιρλί Τζαμί Σερρών («το τζαμί των αλυσίδων», μνημείο του 16ου αιώνα), στις 27 και 28 Ιουλίου 2026, στο πλαίσιο του θεσμού του Υπουργείου Πολιτισμού «Όλη η Ελλάδα ένας Πολιτισμός», με τη διοικητική και οργανωτική ευθύνη της Εθνικής Λυρικής Σκηνής και με την υποστήριξη της Εφορείας Αρχαιοτήτων Σερρών.",
  credits_h="Συντελεστές",
  credits=[("Σύλληψη, Κείμενο, Σκηνοθεσία & Ερμηνεία","Διαμαντής Καραναστάσης"),("Δραματουργία","Έρι Κύργια, Έλενα Τριανταφυλλοπούλου"),("Πρωτότυπη Μουσική","Σταύρος Γασπαράτος"),("Φωτισμοί","Γιώργος Τέλλος"),("Καλλιτεχνική / Εικαστική Επιμέλεια","Εμίρ Κουστουρίτσα"),("Σκηνικός & Ψηφιακός Χώρος","Χριστίνα Κάλμπαρη"),("AI Models / Ψηφιακή Εγκατάσταση","Νίκος Πάχτας (Digital Innovations)"),("Διεύθυνση Παραγωγής","Θάνος Αγγέλης"),("Παραγωγή","ΜΑΡΟΖΟ ΑΜΚΕ")],
  gallery_h="Φωτογραφίες",
  prop_tag="Πρόταση φιλοξενίας", video_l="Η παράσταση", video_h="Δείτε ολόκληρη την παράσταση", video_p="Καταγραφή από την πρώτη παρουσίαση στο Ζιντζιρλί Τζαμί Σερρών, Ιούλιος 2026.", play="Αναπαραγωγή βίντεο",
  cta_h="Φιλοξενήστε τον Αγώνα Λόγων",
  cta_p="Για παρουσίαση της παράστασης στον χώρο σας, στην Ελλάδα ή στο εξωτερικό:",
  back="Διαμαντής Καραναστάσης", other_label="EN", lang_name="English",
  close="Κλείσιμο", prev="Προηγούμενη", next="Επόμενη", skip="Μετάβαση στο περιεχόμενο",
  alts=dict(stage="Ο περφόρμερ στο αναλόγιο απέναντι στο ψηφιακό του αβατάρ, στο Ζιντζιρλί Τζαμί Σερρών",
            face="Το ψηφιακό πρόσωπο του αβατάρ προβαλλόμενο πάνω στον πέτρινο τοίχο",
            mech="Γρανάζια του Μηχανισμού των Αντικυθήρων στην προβολή, ο περφόρμερ στο αναλόγιο",
            audience="Το κοινό στην αυλή του Ζιντζιρλί Τζαμί",
            poster="Η αφίσα της παράστασης"),
),
"en": dict(
  title="Agon: A Contest of Logos", t1="Agon", t2="A Contest of Logos",
  doc_title="Agon: A Contest of Logos — Diamantis Karanastasis",
  kicker="Digital staged reading · Theatre · Music · Artificial Intelligence",
  sub="From the Antikythera Mechanism to Artificial Intelligence",
  by="Concept, text, direction & performance: Diamantis Karanastasis",
  desc="A live encounter between the human creator and his creation. Theatre, original music and a digital AI installation.",
  tagline="A live encounter between the human creator and his creation.",
  intro="Taking the Antikythera Mechanism as its point of departure, Agon: A Contest of Logos brings the ancient Greek tradition of the agon into the age of Artificial Intelligence: a dialogue between human and machine, creator and creation, through theatre, original music and a digital AI installation.",
  facts=[("Form","Digital staged reading"),("Duration","60–70 min"),("Premiere","27 & 28 July 2026"),("Venue","Zinzirli Mosque, Serres, Greece")],
  quote="If you hand me the choice,<br>I will not become human.<br>You will become a machine…",
  quote_by="The performer’s Avatar, to the performer himself",
  perf_h="The Performance",
  perf=["On stage, an actor enters into dialogue with AI-generated digital projections, images of himself appearing in multiple forms and digital entities. The encounter is structured as an “Agon,” the ritualised confrontation of arguments that lies at the heart of ancient Greek comedy and tragedy. An agon, however, without a judge, without a verdict and without a winner."],
  mech_h="The Mechanism",
  mech="At its starting point stands the Antikythera Mechanism, the earliest known analogue “computer” and an extraordinary symbol of human intelligence, technical ingenuity and imagination. From this object, created more than two thousand years ago, the performance unfolds the enduring relationship between human beings and their creations, tracing the evolution of human thought to the contemporary age of Artificial Intelligence.",
  voices_h="The voices",
  voices="Its dramaturgical thread crosses centuries of literature, philosophy, science and human thought. Voices from the past enter into a new dialogue with the present.",
  names=["Hesiod","Aeschylus","Sophocles","Plato","Aristotle","Shakespeare","Mary Shelley","Kafka","Rilke","Alan Turing"],
  names_more="and contemporary thinkers",
  pairs_h="Creator · Creation",
  pairs=[("The artist","the work"),("The craftsman","the machine"),("The parent","the child"),("The human being","language"),("Humanity","technology")],
  question="Who leads?<br><span>The creator or the creation?</span>",
  question_p="And what does it mean for the human being to remain present, responsible and capable of retaining judgement in relation to the systems we ourselves create?",
  music="Original music, light and the digital environment do not function as accompaniment, but as active elements of the dramaturgy. Human voice, sound, image and algorithmically generated digital presence coexist and transform, creating a space in which the boundaries between the human and the technological are constantly redefined.",
  read_h="Digital Staged Reading", form_l="The form",
  read=["Agon: A Contest of Logos is a digital staged reading. The choice of the staged-reading form is not simply a formal device, but lies at the heart of the performance’s artistic research. We are particularly interested in exploring this theatrical form and the distinctive interpretative process it generates: a process in which the performer does not seek to predetermine the images, meanings and worlds the spectator is expected to see, but allows both the text and the live moment to remain open.",
        "The text unfolds before the performer and, freed from the demands of realism or from theatrical forms that might constrain this process, the performer remains in continuous contact with the text, the live moment on stage and the audience. The interpretation is not presented as a closed, predetermined result, but as an active process unfolding in front of the spectators.",
        "In this way, the staged reading becomes an open interpretative space. The spectator is not simply invited to observe a world that has already been constructed for them, but to become its co-creator: to form their own images, open up their own horizons and establish their own relationship with the text."],
  read_end="The digital dimension does not seek to replace this relationship, but to extend it.",
  space_h="Performance Space",
  space=["Agon: A Contest of Logos has been conceived to engage actively with spaces of knowledge, memory, creation and culture, spaces whose identity and function can themselves become part of the performance experience. The relationship between the work and each particular space strengthens the dialogue between memory and the present, knowledge and creation, the human and the technological, the material and the digital.",
         "At the same time, its clear theatrical form and its use of language, music and image allow the work to adapt and be presented with equal consistency across a broad range of artistic, educational and cultural environments."],
  venues=["Museums","Universities","Galleries","Cultural institutions","Research & educational centres","Contemporary art & installation spaces","Venues of historical, architectural or symbolic resonance"],
  aim="The work does not seek to declare a winner between humanity and technology. Its purpose is to create a space for thought and dialogue around the human position in relation to what we create, at a moment when the boundaries between humanism and posthumanism are being redefined.",
  prem_h="Premiere",
  prem="The performance was first presented at the historic Zinzirli Mosque in Serres, Greece (“the mosque of chains”, a 16th-century monument), on 27 and 28 July 2026, as part of the Hellenic Ministry of Culture’s “All of Greece, One Culture” programme, under the administrative and organisational responsibility of the Greek National Opera, with the support of the Ephorate of Antiquities of Serres.",
  credits_h="Credits",
  credits=[("Concept, Text, Direction & Performance","Diamantis Karanastasis"),("Dramaturgy","Eri Kyrgia, Elena Triantafyllopoulou"),("Original Music","Stavros Gasparatos"),("Lighting","Giorgos Tellos"),("Artistic / Visual Curation","Emir Kusturica"),("Scenic & Digital Environment","Christina Kalbari"),("AI Models / Digital Installation","Nikos Pachtas (Digital Innovations)"),("Production Management","Thanos Angelis"),("Production","MAROZO Non-Profit Company")],
  gallery_h="Photographs",
  prop_tag="Presentation for venues", video_l="The performance", video_h="Watch the full performance", video_p="Recorded at the premiere, Zinzirli Mosque, Serres, July 2026.", play="Play video",
  cta_h="Host Agon",
  cta_p="To present the performance at your venue, in Greece or abroad:",
  back="Diamantis Karanastasis", other_label="ΕΛ", lang_name="Ελληνικά",
  close="Close", prev="Previous", next="Next", skip="Skip to content",
  alts=dict(stage="The performer at the lectern facing his digital avatar, Zinzirli Mosque, Serres",
            face="The avatar’s digital face projected onto the stone wall",
            mech="Gears of the Antikythera Mechanism on the projection, the performer at the lectern",
            audience="The audience in the courtyard of the Zinzirli Mosque",
            poster="The performance poster"),
),
}

GALLERY = ["avatar-stage","avatar-face","performer-blue","mechanism","reading-close","performer-amber","audience","gesture","screen-text","mosque-wide","reading-gaze","frontal","night-blue"]
SIZES = {}
from PIL import Image as _I
for g in GALLERY + ["poster"]:
    SIZES[g] = _I.open(os.path.join(OUT, "img/agon", f"{g}{'' if g=='poster' else '-m'}.jpg")).size

CSS = r"""
:root{--paper:#F6F7F6;--ink:#22262A;--rec:#E0262B;--night:#0B0C0E;--night2:#121418;--muted:#8F969D;--line:rgba(246,247,246,.13);--pad:clamp(18px,4.4vw,64px);--max:1200px}
*{box-sizing:border-box;margin:0;padding:0}
html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{background:var(--night);color:var(--paper);font-family:"Archivo",system-ui,sans-serif;font-size:clamp(16px,1.08vw,18.5px);line-height:1.65;-webkit-font-smoothing:antialiased;overflow-x:hidden}
img{display:block;max-width:100%;height:auto}
a{color:inherit}
.wrap{max-width:var(--max);margin-left:auto;margin-right:auto;padding-left:var(--pad);padding-right:var(--pad)}
.skip{position:absolute;left:-999px;top:8px;background:var(--rec);color:#fff;padding:8px 12px;z-index:99}.skip:focus{left:8px}
:focus-visible{outline:2px solid var(--rec);outline-offset:3px}
.top{position:absolute;inset:0 0 auto 0;z-index:5;display:flex;justify-content:space-between;align-items:center;gap:16px;padding:20px var(--pad);font-size:12px;letter-spacing:.16em;text-transform:uppercase}
.top a{text-decoration:none}
.mark span{font-weight:300}.mark b{font-weight:700}
.lang{border:1px solid currentColor;padding:4px 10px;border-radius:2px}
.lang:hover{background:var(--paper);color:var(--night)}
/* hero */
.hero{position:relative;min-height:100svh;display:flex;align-items:flex-end;overflow:hidden;background:#000}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:62% 40%;animation:breathe 22s ease-in-out infinite alternate}
.hero::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(11,12,14,.6) 0%,rgba(11,12,14,0) 26%,rgba(11,12,14,.1) 48%,rgba(11,12,14,.96) 100%),linear-gradient(90deg,rgba(11,12,14,.55),rgba(11,12,14,0) 60%)}
.hero-txt{position:relative;z-index:2;width:100%;padding-bottom:clamp(36px,8vh,96px)}
.kicker{font-size:12px;letter-spacing:.26em;text-transform:uppercase;color:var(--rec);font-weight:700;display:flex;align-items:center;gap:12px}
.kicker::before{content:"";width:10px;height:10px;border-radius:50%;background:var(--rec);flex:none;animation:blink 1.6s steps(2) infinite}
h1{text-transform:uppercase;line-height:.86;letter-spacing:-.012em;margin:.3em 0 .32em}
h1 b{display:block;font-weight:800;font-variation-settings:"wdth" 118;font-size:clamp(54px,12.4vw,196px)}
h1 span{display:block;font-weight:300;font-variation-settings:"wdth" 118;font-size:clamp(40px,8.4vw,132px)}
html[lang=en] h1 span{font-size:clamp(30px,6.2vw,98px)}
.sub{font-size:clamp(17px,1.9vw,26px);font-weight:300;font-variation-settings:"wdth" 96;max-width:30em;line-height:1.3}
.by{margin-top:16px;font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:#B9BEC3}
h1 b,h1 span,.sub,.by{opacity:0;animation:rise 1s forwards}
h1 b{animation-delay:.15s}h1 span{animation-delay:.3s}.sub{animation-delay:.5s}.by{animation-delay:.65s}
@keyframes rise{from{opacity:0;transform:translateY(26px)}to{opacity:1;transform:none}}
@keyframes breathe{from{transform:scale(1.02)}to{transform:scale(1.08)}}
@keyframes blink{50%{opacity:.15}}
/* generic */
section{padding:clamp(72px,11vw,150px) 0}
.label{font-size:12px;letter-spacing:.26em;text-transform:uppercase;color:var(--muted);margin-bottom:28px;display:flex;align-items:center;gap:14px}
.label::before{content:"";width:28px;height:2px;background:var(--rec)}
h2{font-weight:800;font-variation-settings:"wdth" 112;text-transform:uppercase;font-size:clamp(30px,4.4vw,64px);line-height:.95;letter-spacing:-.01em;margin-bottom:36px}
.lede{font-size:clamp(21px,2.3vw,34px);line-height:1.34;font-weight:300;font-variation-settings:"wdth" 92}
.prose p+p{margin-top:1.1em}
.mid{font-size:clamp(19px,1.75vw,26px);line-height:1.42;font-weight:300;color:var(--paper);font-variation-settings:"wdth" 94}
.prose{max-width:44em;color:#DADDDF}
.reveal{opacity:0;transform:translateY(30px);transition:opacity 1s,transform 1s}
.reveal.in{opacity:1;transform:none}
/* intro */
.intro .tag{font-size:13px;letter-spacing:.2em;text-transform:uppercase;color:var(--rec);font-weight:700;margin-bottom:22px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--line);margin-top:clamp(48px,7vw,90px)}
.facts div{padding:22px 18px 0 0;border-right:1px solid var(--line)}
.facts div:last-child{border-right:0}
.facts dt{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:var(--muted);margin-bottom:8px}
.facts dd{font-size:clamp(16px,1.4vw,20px);font-weight:600;font-variation-settings:"wdth" 100;line-height:1.3}
.facts div+div{padding-left:18px}
/* full-bleed quote */
.bleed{position:relative;min-height:92svh;display:flex;align-items:center;padding:0;overflow:hidden;background:#000}
.bleed img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 35%;opacity:.72}
.bleed::after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,12,14,.92) 0%,rgba(11,12,14,.55) 45%,rgba(11,12,14,.1) 80%)}
.bleed blockquote{position:relative;z-index:2;font-size:clamp(26px,3.6vw,54px);line-height:1.18;font-weight:300;font-style:italic;font-variation-settings:"wdth" 88;max-width:15em}
.bleed blockquote::before{content:"«";display:block;font-style:normal;font-weight:800;color:var(--rec);font-size:1.6em;line-height:.8;margin-bottom:.1em}
html[lang=en] .bleed blockquote::before{content:"“"}
.bleed cite{display:block;margin-top:28px;font-style:normal;font-size:12px;letter-spacing:.22em;text-transform:uppercase;color:#B9BEC3}
/* split */
.split{display:grid;grid-template-columns:minmax(0,6fr) minmax(0,5fr);gap:clamp(32px,6vw,96px);align-items:center}
.split.rev{grid-template-columns:minmax(0,5fr) minmax(0,6fr)}
.split.rev figure{order:2}
.split figure img{width:100%;aspect-ratio:4/3;object-fit:cover}
.diptych{display:grid;grid-template-columns:1fr 1fr;gap:clamp(8px,1vw,14px);margin-top:clamp(56px,8vw,110px)}
.diptych img{width:100%;aspect-ratio:4/5;object-fit:cover}
/* voices */
.voices{background:var(--night2);border-top:1px solid var(--line);border-bottom:1px solid var(--line);overflow:hidden}
.marquee{display:flex;width:max-content;animation:scroll 48s linear infinite;margin:clamp(36px,5vw,64px) 0}
.marquee ul{display:flex;list-style:none}
.marquee li{font-weight:800;font-variation-settings:"wdth" 118;text-transform:uppercase;font-size:clamp(34px,5.6vw,88px);line-height:1;white-space:nowrap;padding-right:.5em;color:transparent;-webkit-text-stroke:1px rgba(246,247,246,.55)}
.marquee li:nth-child(3n+1){color:var(--paper);-webkit-text-stroke:0}
.marquee li::after{content:"·";color:var(--rec);-webkit-text-stroke:0;padding-left:.5em}
@keyframes scroll{to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.marquee{animation:none;flex-wrap:wrap;width:auto}.marquee ul+ul{display:none}.hero img{animation:none}}
.voices .more{color:var(--muted);font-size:13px;letter-spacing:.16em;text-transform:uppercase}
/* pairs */
.pairs{list-style:none;border-top:1px solid var(--line)}
.pairs li{display:grid;grid-template-columns:1fr auto 1fr;align-items:center;gap:clamp(12px,3vw,40px);padding:clamp(14px,2vw,22px) 0;border-bottom:1px solid var(--line);font-size:clamp(20px,2.6vw,38px);font-weight:300;font-variation-settings:"wdth" 96;line-height:1.15}
.pairs li span:first-child{text-align:right}
.pairs li i{width:clamp(34px,6vw,90px);height:2px;background:var(--rec);position:relative}
.pairs li i::before,.pairs li i::after{content:"";position:absolute;top:-4px;width:10px;height:10px;border-radius:50%;background:var(--rec)}
.pairs li i::before{left:-5px}.pairs li i::after{right:-5px;background:transparent;border:2px solid var(--rec);box-sizing:border-box}
.ask{margin-top:clamp(72px,10vw,140px);text-align:center}
.ask h3{font-weight:800;font-variation-settings:"wdth" 116;text-transform:uppercase;font-size:clamp(40px,7vw,110px);line-height:.92;letter-spacing:-.01em}
.ask h3 span{display:block;font-weight:300;font-size:.42em;letter-spacing:0;margin-top:.4em;text-transform:none;font-variation-settings:"wdth" 92}
.ask p{max-width:36em;margin:28px auto 0;color:#C4C9CD}
/* paper section */
.paper{background:var(--paper);color:var(--ink)}
.paper .label{color:#6A7178}
.paper .prose{color:#33383D}
.paper .endnote{margin-top:1.6em;font-size:clamp(19px,1.8vw,26px);font-weight:600;font-variation-settings:"wdth" 96;line-height:1.3;border-left:3px solid var(--rec);padding-left:20px;max-width:28em;color:var(--ink)}
.read{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:clamp(32px,6vw,96px);align-items:start}
.read figure{position:sticky;top:40px}
.read figure img{width:100%;aspect-ratio:4/5;object-fit:cover}
/* space */
.wide img{width:100%;max-height:88svh;object-fit:cover}
.venues{display:flex;flex-wrap:wrap;gap:10px;list-style:none;margin:36px 0 0}
.venues li{border:1px solid var(--line);padding:8px 14px;font-size:13px;letter-spacing:.08em;text-transform:uppercase;border-radius:40px}
.aim{margin-top:clamp(48px,6vw,80px);font-size:clamp(20px,2vw,30px);font-weight:300;line-height:1.38;max-width:34em;font-variation-settings:"wdth" 92}
/* premiere + poster */
.prem{display:grid;grid-template-columns:minmax(0,7fr) minmax(0,4fr);gap:clamp(32px,6vw,96px);align-items:center}
.prem figure img{width:100%;box-shadow:0 30px 80px rgba(0,0,0,.6)}
/* credits */
.credits{display:grid;grid-template-columns:1fr 1fr;column-gap:clamp(24px,5vw,80px);list-style:none;border-top:1px solid var(--line)}
.credits li{padding:16px 0;border-bottom:1px solid var(--line);display:flex;flex-direction:column;gap:2px}
.credits li span{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--muted)}
.credits li b{font-weight:600;font-size:clamp(17px,1.4vw,21px);font-variation-settings:"wdth" 100}
.credits li:first-child{grid-column:1/-1}
.credits li:first-child b{font-size:clamp(24px,2.6vw,38px);font-weight:800;text-transform:uppercase;font-variation-settings:"wdth" 112}
/* gallery */
.gal{columns:3 320px;column-gap:10px;padding:0 var(--pad)}
.gal button{display:block;width:100%;margin:0 0 10px;padding:0;border:0;background:none;cursor:zoom-in;break-inside:avoid;overflow:hidden}
.gal img{width:100%;transition:transform .6s,opacity .4s;opacity:.92}
.gal button:hover img{transform:scale(1.03);opacity:1}
.lb{position:fixed;inset:0;z-index:50;background:rgba(6,7,8,.96);display:flex;align-items:center;justify-content:center}
.lb[hidden]{display:none}
.lb img{max-width:92vw;max-height:88vh;object-fit:contain}
.lb button{position:absolute;background:none;border:0;color:var(--paper);font-size:34px;cursor:pointer;padding:14px;line-height:1}
.lb button:hover{color:var(--rec)}
.lb-x{top:10px;right:14px}.lb-p{left:8px;top:50%;transform:translateY(-50%)}.lb-n{right:8px;top:50%;transform:translateY(-50%)}
.lb-c{position:absolute;bottom:16px;left:0;right:0;text-align:center;font-size:12px;letter-spacing:.2em;color:var(--muted)}
/* video (proposal) */
.player{position:relative;aspect-ratio:16/9;background:#000;overflow:hidden}
.player iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.vposter{position:absolute;inset:0;border:0;padding:0;background:none;cursor:pointer;display:block;width:100%}
.vposter img{width:100%;height:100%;object-fit:cover;opacity:.7;transition:opacity .4s}
.vposter:hover img{opacity:.9}
.vplay{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);width:clamp(68px,8vw,104px);aspect-ratio:1;border-radius:50%;background:var(--rec);box-shadow:0 10px 40px rgba(0,0,0,.5)}
.vplay::after{content:"";position:absolute;left:54%;top:50%;transform:translate(-50%,-50%);border-left:clamp(20px,2.4vw,30px) solid #fff;border-top:clamp(12px,1.5vw,18px) solid transparent;border-bottom:clamp(12px,1.5vw,18px) solid transparent}
.vnote{margin-top:14px;font-size:13px;letter-spacing:.06em;color:var(--muted)}
/* cta */
.cta{text-align:center;border-top:1px solid var(--line)}
.cta h2{margin-bottom:20px}
.cta p{color:#C4C9CD;max-width:32em;margin:0 auto}
.bigmail{display:inline-block;margin-top:30px;font-size:clamp(20px,3vw,40px);font-weight:700;font-variation-settings:"wdth" 104;text-decoration:none;border-bottom:3px solid var(--rec);padding-bottom:6px}
.bigmail:hover{color:var(--rec)}
.foot{padding:34px var(--pad);border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--muted)}
.foot a{text-decoration:none}.foot a:hover{color:var(--paper)}
@media (max-width:860px){
 .hero img{object-position:80% 40%}
 .facts{grid-template-columns:1fr 1fr}.facts div:nth-child(2){border-right:0}.facts div:nth-child(3){padding-left:0}
 .split,.split.rev,.read,.prem{grid-template-columns:1fr}.split.rev figure{order:0}
 .read figure{position:static}.read figure img{aspect-ratio:4/3}
 .credits{grid-template-columns:1fr}
 .bleed::after{background:linear-gradient(0deg,rgba(11,12,14,.95) 10%,rgba(11,12,14,.25) 70%)}.bleed{align-items:flex-end;padding-bottom:56px}
 .pairs li{font-size:19px}
 .prem figure{max-width:340px}
}
"""

def page(lang, prop=False):
    t = T[lang]; o = "en" if lang == "el" else "el"; A = t["alts"]
    U = PURL if prop else URL
    canon = BASE + U[lang]
    facts = "".join(f"<div><dt>{E(k)}</dt><dd>{E(v)}</dd></div>" for k, v in t["facts"])
    names = "<ul>" + "".join(f"<li>{E(n)}</li>" for n in t["names"]) + "</ul>"
    pairs = "".join(f"<li><span>{E(a)}</span><i aria-hidden=\"true\"></i><span>{E(b)}</span></li>" for a, b in t["pairs"])
    venues = "".join(f"<li>{E(v)}</li>" for v in t["venues"])
    credits = "".join(f"<li><span>{E(r)}</span><b>{E(n)}</b></li>" for r, n in t["credits"])
    gal = "".join(f'<button data-full="/img/agon/{g}.jpg" aria-label="{E(t["gallery_h"])} {i+1}"><img src="/img/agon/{g}-m.jpg" width="{SIZES[g][0]}" height="{SIZES[g][1]}" alt="" loading="lazy"></button>' for i, g in enumerate(GALLERY))
    P = lambda xs: "".join(f"<p>{E(x)}</p>" for x in xs)
    space = f'''<section class="wrap">
  <p class="label">{E(t['space_h'])}</p>
  <div class="prose reveal">{P(t['space'])}</div>
  <ul class="venues reveal">{venues}</ul>
  <p class="aim reveal">{E(t['aim'])}</p>
</section>
'''
    video = ""
    if prop:
        video = f'''<section class="wrap video-sec" id="video">
  <p class="label">{E(t['video_l'])}</p>
  <h2>{E(t['video_h'])}</h2>
  <div class="player reveal"><button class="vposter" data-src="{VIMEO}" aria-label="{E(t['play'])}"><img src="/img/agon/audience.jpg" alt="" loading="lazy"><span class="vplay" aria-hidden="true"></span></button></div>
  <p class="vnote">{E(t['video_p'])}</p>
</section>
{space}'''
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(t['doc_title'])}</title>
<meta name="description" content="{E(t['desc'])}">
{'<meta name="robots" content="noindex, nofollow">' if prop else ''}
<link rel="canonical" href="{canon}">
<link rel="alternate" hreflang="{lang}" href="{canon}">
<link rel="alternate" hreflang="{o}" href="{BASE}{U[o]}">
<meta property="og:title" content="{E(t['doc_title'])}">
<meta property="og:description" content="{E(t['desc'])}">
<meta property="og:image" content="{BASE}/img/agon/og.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:url" content="{canon}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:ital,wdth,wght@0,62..125,300..800;1,62..125,300..800&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="/img/agon/avatar-stage.jpg">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">{E(t['skip'])}</a>
<header class="top">
  <a class="mark" href="{'/' if lang=='el' else '/en/'}"><span>{E(t['back'].split()[0])}</span> <b>{E(t['back'].split()[1])}</b></a>
  <a class="lang" href="{U[o]}" hreflang="{o}" lang="{o}" title="{E(t['lang_name'])}">{t['other_label']}</a>
</header>
<main id="main">
<section class="hero" style="padding:0">
  <img src="/img/agon/avatar-stage.jpg" alt="{E(A['stage'])}" fetchpriority="high">
  <div class="hero-txt wrap">
    <p class="kicker">{E(t['prop_tag']) + ' · ' if prop else ''}{E(t['kicker'])}</p>
    <h1><b>{E(t['t1'])}</b><span>{E(t['t2'])}</span></h1>
    <p class="sub">{E(t['sub'])}</p>
    <p class="by">{E(t['by'])}</p>
  </div>
</section>

<section class="intro wrap">
  <p class="tag reveal">{E(t['tagline'])}</p>
  <p class="lede reveal">{E(t['intro'])}</p>
  <dl class="facts reveal">{facts}</dl>
</section>
{video}
<section class="bleed">
  <img src="/img/agon/avatar-face.jpg" alt="{E(A['face'])}" loading="lazy">
  <div class="wrap" style="width:100%"><blockquote class="reveal">{t['quote']}<cite>{E(t['quote_by'])}</cite></blockquote></div>
</section>

<section class="wrap">
  <div class="split">
    <div class="reveal"><p class="label">{E(t['perf_h'])}</p><div class="prose"><p class="mid">{E(t['perf'][0])}</p></div></div>
    <figure class="reveal"><img src="/img/agon/reading-close-m.jpg" alt="" loading="lazy"></figure>
  </div>
  <div class="split rev" style="margin-top:clamp(64px,9vw,130px)">
    <div class="reveal"><p class="label">{E(t['mech_h'])}</p><div class="prose"><p>{E(t['mech'])}</p><p>{E(t['music'])}</p></div></div>
    <figure class="reveal"><img src="/img/agon/mechanism-m.jpg" alt="{E(A['mech'])}" loading="lazy"></figure>
  </div>
  <div class="diptych reveal"><img src="/img/agon/performer-blue-m.jpg" alt="" loading="lazy"><img src="/img/agon/performer-amber-m.jpg" alt="" loading="lazy"></div>
</section>

<section class="voices">
  <div class="wrap"><p class="label">{E(t['voices_h'])}</p><p class="prose reveal">{E(t['voices'])}</p></div>
  <div class="marquee" aria-label="{E(', '.join(t['names']))}">{names}<ul aria-hidden="true">{''.join(f'<li>{E(n)}</li>' for n in t['names'])}</ul></div>
  <div class="wrap"><p class="more">… {E(t['names_more'])}</p></div>
</section>

<section class="wrap">
  <p class="label">{E(t['pairs_h'])}</p>
  <ul class="pairs reveal">{pairs}</ul>
  <div class="ask reveal"><h3>{t['question']}</h3><p>{E(t['question_p'])}</p></div>
</section>

<section class="paper">
  <div class="wrap read">
    <figure class="reveal"><img src="/img/agon/gesture-m.jpg" alt="" loading="lazy"></figure>
    <div><p class="label">{E(t['form_l'])}</p><h2>{E(t['read_h'])}</h2><div class="prose">{P(t['read'])}</div><p class="endnote">{E(t['read_end'])}</p></div>
  </div>
</section>

<section class="wide" style="padding:0"><img src="/img/agon/audience.jpg" alt="{E(A['audience'])}" loading="lazy"></section>

{'' if prop else space}

<section class="wrap" style="padding-top:0">
  <div class="prem">
    <div class="reveal"><p class="label">{E(t['prem_h'])}</p><p class="mid">{E(t['prem'])}</p></div>
    <figure class="reveal"><img src="/img/agon/poster.jpg" width="{SIZES['poster'][0]}" height="{SIZES['poster'][1]}" alt="{E(A['poster'])}" loading="lazy"></figure>
  </div>
</section>

<section class="wrap" style="padding-top:0">
  <p class="label">{E(t['credits_h'])}</p>
  <ul class="credits">{credits}</ul>
</section>

<section style="padding-top:0">
  <div class="wrap"><p class="label">{E(t['gallery_h'])}</p></div>
  <div class="gal">{gal}</div>
  <div class="lb" role="dialog" aria-modal="true" hidden>
    <button class="lb-x" aria-label="{E(t['close'])}">&times;</button>
    <button class="lb-p" aria-label="{E(t['prev'])}">&#8592;</button>
    <img alt="">
    <button class="lb-n" aria-label="{E(t['next'])}">&#8594;</button>
    <span class="lb-c"></span>
  </div>
</section>

<section class="cta wrap">
  <p class="label" style="justify-content:center">{E(t['title'])}</p>
  <h2>{E(t['cta_h'])}</h2>
  <p>{E(t['cta_p'])}</p>
  <a class="bigmail" href="mailto:{MAIL}?subject={E(t['title'])}">{MAIL}</a>
</section>
</main>
<footer class="foot">
  <span>© <span id="yr">2026</span> {E(t['back'])}</span>
  <a href="{'/' if lang=='el' else '/en/'}">→ diamantiskaranastasis.com</a>
</footer>
<script>
document.querySelectorAll('.vposter').forEach(b=>b.onclick=()=>{{const f=document.createElement('iframe');f.src=b.dataset.src;f.allow='autoplay; fullscreen; picture-in-picture';f.allowFullscreen=true;f.title='Agon';b.replaceWith(f);}});
document.getElementById('yr').textContent=new Date().getFullYear();
const io=new IntersectionObserver(es=>es.forEach(e=>{{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}}),{{rootMargin:'0px 0px -8% 0px'}});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
const shots=[...document.querySelectorAll('.gal button')],lb=document.querySelector('.lb'),li=lb.querySelector('img'),lc=lb.querySelector('.lb-c');let cur=0,x0=null;
const show=i=>{{cur=(i+shots.length)%shots.length;li.src=shots[cur].dataset.full;lc.textContent=(cur+1)+' / '+shots.length;}};
const open=i=>{{show(i);lb.hidden=false;document.body.style.overflow='hidden';lb.querySelector('.lb-x').focus();}};
const close=()=>{{lb.hidden=true;document.body.style.overflow='';shots[cur].focus();}};
shots.forEach((b,i)=>b.onclick=()=>open(i));
lb.querySelector('.lb-x').onclick=close;lb.querySelector('.lb-p').onclick=e=>{{e.stopPropagation();show(cur-1)}};lb.querySelector('.lb-n').onclick=e=>{{e.stopPropagation();show(cur+1)}};
lb.onclick=e=>{{if(e.target===lb)close();}};
document.addEventListener('keydown',e=>{{if(lb.hidden)return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1);}});
lb.addEventListener('touchstart',e=>{{x0=e.touches[0].clientX}},{{passive:true}});
lb.addEventListener('touchend',e=>{{if(x0===null)return;const d=e.changedTouches[0].clientX-x0;if(Math.abs(d)>50)show(cur+(d<0?1:-1));x0=null;}});
</script>
</body>
</html>
"""

for prop, U in ((False, URL), (True, PURL)):
    for lang in ("el", "en"):
        p = os.path.join(OUT, U[lang].strip("/"), "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(page(lang, prop))
print("agon built")
