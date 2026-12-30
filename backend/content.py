# مسودة أوصاف: لازم تتراجع من مصدرين موثوقين قبل العرض
SITES_AR = {"Grand Egyptian Museum": "المتحف المصري الكبير", "Egyptian Museum": "المتحف المصري بالتحرير", "Luxor Museum": "متحف الأقصر"}
# id: (الاسم بالعربي، الوصف بالعربي، الوصف بالإنجليزي)
CONTENT = {
"Q9048095": ("قناع توت عنخ آمون", "قناع من الذهب المطعّم كان يغطي رأس مومياء الملك توت عنخ آمون من الأسرة 18، واكتُشف مع مقبرته التي عثر عليها هوارد كارتر سنة 1922.", "A gold mask with inlays that covered the head of Tutankhamun's mummy (18th Dynasty). It came from the tomb Howard Carter found in 1922."),
"Q130609110": ("تمثال رمسيس الثاني الضخم", "تمثال ضخم من الجرانيت لرمسيس الثاني من منطقة ميت رهينة (منف القديمة). وقف سنوات في ميدان رمسيس قبل نقله للمتحف المصري الكبير.", "A colossal granite statue of Ramesses II from Mit Rahina (ancient Memphis). It stood for years in Ramses Square before moving to the Grand Egyptian Museum."),
"Q368138": ("صلاية نارمر", "لوح حجري منقوش من حوالي 3100 ق.م، عُثر عليه في هيراكونبوليس، ويظهر الملك نارمر بتاجي الصعيد والدلتا، ويرتبط بتوحيد مصر.", "A carved stone palette from about 3100 BC, found at Hierakonpolis. It shows King Narmer wearing the crowns of Upper and Lower Egypt and is linked to unification."),
"Q754378": ("لوحة مرنبتاح", "لوحة من الجرانيت تسجل انتصارات الملك مرنبتاح ابن رمسيس الثاني، وتحتوي على أقدم ذكر معروف لاسم إسرائيل.", "A granite stela recording the victories of Merneptah, son of Ramesses II. It holds the earliest known mention of the name Israel."),
"Q50299500": ("تمثال أمنحتب الثالث والملكة تي", "تمثال عائلي ضخم من الحجر الجيري للملك أمنحتب الثالث وزوجته تي ومعهما ثلاث من بناتهما، من مدينة هابو.", "A colossal limestone family group of Amenhotep III and Queen Tiye with three of their daughters, from Medinet Habu."),
"Q136723428": ("تمثال توت عنخ آمون على قارب البردي", "تمثال من الخشب المذهّب من مقبرة توت عنخ آمون، يظهر الملك واقفًا على طوف من البردي ممسكًا بحربة.", "A gilded wooden statue from Tutankhamun's tomb showing the king on a papyrus float, holding a harpoon."),
"Q126031389": ("تمثال تحتمس الثالث", "تمثال من حجر داكن مصقول للملك تحتمس الثالث من خبيئة الكرنك، ويعد من أجمل صوره.", "A polished dark stone statue of Thutmose III from the Karnak cachette, considered one of his finest portraits."),
"Q6140995": ("صندوق أحشاء توت عنخ آمون", "صندوق من الألباستر المصري من مقبرة توت عنخ آمون، حُفظت فيه أحشاء الملك بعد التحنيط.", "An Egyptian alabaster chest from Tutankhamun's tomb that held the king's embalmed internal organs."),
"Q1347779": ("تمثال الملك خوفو", "تمثال صغير من العاج يمثل خوفو صاحب الهرم الأكبر، عثر عليه فلندرز بتري في أبيدوس سنة 1903.", "A tiny ivory statuette of Khufu, builder of the Great Pyramid, found by Flinders Petrie at Abydos in 1903."),
"Q3349925": ("إوز ميدوم", "مشهد مرسوم بألوان زاهية للإوز من مصطبة نفر ماعت وإيتت في ميدوم، من الأسرة الرابعة.", "A vividly painted scene of geese from the mastaba of Nefermaat and Itet at Meidum, 4th Dynasty."),
"Q28670005": ("تمثال الملك زوسر", "تمثال جالس من الحجر الجيري للملك زوسر، وُجد في سرداب بجوار هرمه المدرج في سقارة.", "A seated limestone statue of King Djoser, found in a serdab beside his Step Pyramid at Saqqara."),
"Q30881023": ("تمثال سوبك وأمنحتب الثالث", "تمثال من الألباستر المصري يظهر الإله سوبك برأس تمساح مع الملك أمنحتب الثالث.", "An Egyptian alabaster group showing the crocodile-headed god Sobek with King Amenhotep III."),
"Q489354": ("لوحة عنخ إف إن خنسو", "لوحة خشبية ملونة للكاهن عنخ إف إن خنسو، أحد كهنة الإله مونتو في طيبة.", "A painted wooden stela of Ankh-ef-en-Khonsu, a priest of the god Montu at Thebes."),
"Q6076694": ("هريم أمنمحات الثالث", "قمة هرم من الجرانيت الأسود تخص الملك أمنمحات الثالث، من دهشور.", "A black granite capstone from the pyramid of Amenemhat III at Dahshur."),
"Q21082769": ("تمثال كا الملك حور", "تمثال خشبي للملك حور من دهشور، وعلى رأسه ذراعان مرفوعتان ترمزان للكا، أي القرين.", "A wooden statue of King Hor from Dahshur, with two raised arms on its head, the sign of the ka spirit."),
"Q130250337": ("مومياء أحمس الأول", "مومياء أحمس الأول مؤسس الأسرة 18 الذي طرد الهكسوس، وعُثر عليها في خبيئة الدير البحري.", "The mummy of Ahmose I, founder of the 18th Dynasty who expelled the Hyksos, found in the Deir el-Bahari cache."),
"Q130492322": ("تمثال ضخم لأخناتون أو نفرتيتي", "تمثال ضخم من معبد آتون في الكرنك بأسلوب فن العمارنة، ويختلف العلماء هل يمثل أخناتون أم نفرتيتي.", "A colossus from the Aten temple at Karnak in Amarna style. Scholars debate whether it shows Akhenaten or Nefertiti."),
"Q28670007": ("تمثال الملك خع سخموي", "تمثال جالس للملك خع سخموي من نهاية الأسرة الثانية، عُثر عليه في هيراكونبوليس.", "A seated statue of King Khasekhemwy, from the end of the 2nd Dynasty, found at Hierakonpolis."),
"Q41871970": ("هريم الملك خنجر", "قمة هرم للملك خنجر من الأسرة 13، من مجموعته الهرمية في جنوب سقارة.", "The capstone of King Khendjer's pyramid at South Saqqara, 13th Dynasty."),
"Q48801858": ("قناع مومياء تويا", "قناع جنائزي مذهّب لتويا والدة الملكة تي، من مقبرتها مع زوجها يويا في وادي الملوك.", "The gilded funerary mask of Tjuyu, mother of Queen Tiye, from the tomb she shared with Yuya in the Valley of the Kings."),
"Q126031406": ("تابوت الملكة تاوسرت", "تابوت حجري يرتبط بالملكة تاوسرت التي حكمت مصر في نهاية الأسرة 19.", "A stone sarcophagus associated with Queen Twosret, who ruled Egypt at the end of the 19th Dynasty."),
"Q67508087": ("كرسي توت عنخ آمون من الأبنوس والعاج", "كرسي من الأبنوس المطعّم بالعاج من الأثاث الذي وُجد في مقبرة توت عنخ آمون.", "A chair of ebony inlaid with ivory, part of the furniture found in Tutankhamun's tomb."),
"Q1054563": ("قائمة سقارة", "لوح من مقبرة الكاتب تونري في سقارة، من عهد رمسيس الثاني، يسجل أسماء ملوك سابقين.", "A king list from the tomb of the scribe Tjuneroy at Saqqara, from the reign of Ramesses II."),
"Q125611734": ("نموذج الرماة النوبيين", "مجموعة خشبية لفرقة من الرماة النوبيين في صفوف، من مقبرة مسحتي في أسيوط.", "A wooden model of Nubian archers marching in ranks, from the tomb of Mesehti at Asyut."),
"Q126031393": ("تمثال أمنمحات الثالث واقفًا", "تمثال للملك أمنمحات الثالث من الأسرة 12، المعروف بمشروعاته في الفيوم.", "A statue of Amenemhat III of the 12th Dynasty, known for his works in the Faiyum."),
"Q67400580": ("صدرية العقاب", "حلية للصدر على شكل طائر العقاب، رمز الحماية وربة الصعيد نخبت.", "A chest ornament shaped as a vulture, a protective symbol of Nekhbet, goddess of Upper Egypt."),
"Q55633932": ("تمثال الملك نفر إف رع", "تمثال صغير للملك نفر إف رع من الأسرة الخامسة من أبو صير، ويحمي رأسه من الخلف صقر حورس.", "A small statue of King Neferefre (5th Dynasty) from Abusir, with the Horus falcon protecting the back of his head."),
"Q63876260": ("صدرية حورس بقرص الشمس", "حلية للصدر على شكل الصقر حورس يعلوه قرص الشمس.", "A chest ornament shaped as the falcon god Horus crowned with the sun disk."),
"Q125997749": ("تمثال الكتلة لنسباقاشوتي", "تمثال كتلة، وهو طراز يظهر صاحبه جالسًا ضامًّا ركبتيه، يمثل المسؤول نسباقاشوتي.", "A block statue, a form showing the owner squatting with knees drawn up, of the official Nespaqashuty."),
}

# أوصاف كاملة لأشهر 10 قطع (مسودة برضه)
FULL = {
"Q9048095": ("""قناع توت عنخ آمون من أشهر القطع الأثرية في العالم. صُنع من الذهب وطُعّم باللازورد وأحجار ملونة وزجاج، ويزن حوالي 10 كيلوجرامات، وكان يغطي رأس وكتفي مومياء الملك.

يظهر الملك بغطاء الرأس المخطط «النمس»، وعلى جبهته النسر والكوبرا رمزا حماية الصعيد والدلتا، وله لحية معقوفة مثل لحية المعبود أوزير. وعلى ظهره نص سحري لحماية الملك في العالم الآخر.

حكم توت عنخ آمون في أواخر الأسرة 18 وتوفي شابًا. اكتشف هوارد كارتر مقبرته في وادي الملوك سنة 1922 وكانت شبه كاملة.""", """The mask of Tutankhamun is one of the most famous objects in the world. It is made of gold inlaid with lapis lazuli, coloured stones and glass, weighs about 10 kg, and covered the head and shoulders of the king's mummy.

The king wears the striped nemes headcloth with the vulture and cobra on his brow, protectors of Upper and Lower Egypt, and the curved beard of the god Osiris. A protective spell is inscribed on the back.

Tutankhamun ruled late in the 18th Dynasty and died young. Howard Carter found his largely intact tomb in the Valley of the Kings in 1922."""),
"Q130609110": ("""تمثال ضخم من الجرانيت الأحمر للملك رمسيس الثاني، أشهر ملوك الأسرة 19، الذي حكم حوالي 66 سنة وترك معابد كثيرة منها أبو سمبل.

عُثر عليه مكسورًا في ميت رهينة، موقع مدينة منف القديمة. وفي خمسينيات القرن العشرين نُصب في ميدان باب الحديد الذي عُرف بعدها بميدان رمسيس.

لحمايته من التلوث والاهتزاز نُقل سنة 2006 إلى موقع المتحف المصري الكبير، وهو الآن يستقبل الزوار في البهو العظيم.""", """A colossal red granite statue of Ramesses II, the best-known king of the 19th Dynasty, who ruled for about 66 years and built many monuments, including Abu Simbel.

It was found in pieces at Mit Rahina, ancient Memphis. In the 1950s it was set up in the Cairo square that became known as Ramses Square.

To protect it from pollution and vibration it was moved in 2006 to the Grand Egyptian Museum site, and it now greets visitors in the Grand Hall."""),
"Q368138": ("""صلاية نارمر لوح من حجر الشست ارتفاعه حوالي 64 سم، من حوالي 3100 ق.م. عُثر عليها في هيراكونبوليس (الكوم الأحمر) أواخر القرن التاسع عشر.

على وجه يظهر الملك بالتاج الأبيض للصعيد وهو يضرب عدوًا، وعلى الوجه الآخر يلبس التاج الأحمر للدلتا في موكب نصر. وفي الوسط حيوانان تتشابك رقبتاهما.

تعتبر من أقدم الوثائق التاريخية المصرية، ويربطها كثير من العلماء بتوحيد الوجهين، مع نقاش حول هل تسجل حدثًا بعينه أم ترمز لسلطة الملك.""", """The Narmer Palette is a schist slab about 64 cm high from around 3100 BC, found at Hierakonpolis in the late nineteenth century.

On one side the king wears the White Crown of Upper Egypt and strikes an enemy. On the other he wears the Red Crown of Lower Egypt in a victory procession, above two animals with entwined necks.

It is among Egypt's earliest historical documents. Many link it to unification, though scholars debate whether it records a real event or symbolises royal power."""),
"Q754378": ("""لوحة كبيرة من الجرانيت ارتفاعها حوالي 3 أمتار، كانت في الأصل للملك أمنحتب الثالث ثم استخدم مرنبتاح ظهرها.

يحتفل النص، المؤرخ بالعام الخامس من حكمه، بانتصاره على الليبيين، وفي نهايته قائمة بأماكن وشعوب في بلاد كنعان منها «إسرائيل»، وهو أقدم ذكر معروف للاسم.

اكتشفها فلندرز بتري سنة 1896 في معبد مرنبتاح الجنائزي بطيبة.""", """A large granite stela about 3 metres high. It first belonged to Amenhotep III, and Merneptah reused its back.

The text, dated to his fifth year, celebrates victory over the Libyans. It ends with places and peoples in Canaan, including Israel, the earliest known mention of the name.

Flinders Petrie discovered it in 1896 in Merneptah's mortuary temple at Thebes."""),
"Q50299500": ("""أحد أكبر التماثيل العائلية في مصر القديمة، ارتفاعه حوالي 7 أمتار، من الحجر الجيري، ويتصدر البهو الرئيسي في المتحف المصري.

يجلس أمنحتب الثالث بجوار الملكة تي بنفس الحجم تقريبًا، وهذا يعكس مكانتها الكبيرة، وعند أقدامهما ثلاث من بناتهما.

جاء من مدينة هابو غرب الأقصر، وأُعيد تجميعه من قطع كثيرة. وعصر أمنحتب الثالث من أزهى عصور الأسرة 18.""", """One of the largest family statues from ancient Egypt, about 7 metres high and carved in limestone. It dominates the main hall of the Egyptian Museum.

Amenhotep III sits beside Queen Tiye, shown at almost the same size, which reflects her high status. Three of their daughters stand at their feet.

It came from Medinet Habu on the west bank at Luxor and was reassembled from many pieces. His reign was one of the richest of the 18th Dynasty."""),
"Q136723428": ("""تمثال من الخشب المغطى بطبقة ذهب، من مقبرة توت عنخ آمون، يمثل الملك بالتاج الأحمر واقفًا على قارب صغير من البردي ويمسك بحربة.

المشهد رمزي: الملك يقوم بدور المعبود حورس وهو يصطاد فرس النهر الذي يمثل قوى الشر والفوضى. ولا يظهر فرس النهر نفسه، لأن تصويره كان قد يُعتبر خطرًا على الملك.""", """A gilded wooden statue from Tutankhamun's tomb showing the king in the Red Crown, standing on a small papyrus skiff and holding a harpoon.

The scene is symbolic: the king acts as the god Horus hunting the hippopotamus, a force of chaos. The animal itself is not shown, probably because its image was thought dangerous to the king."""),
"Q6140995": ("""صندوق من الألباستر المصري (الكالسيت) مقسم من الداخل إلى أربعة تجاويف، حُفظت فيها أحشاء الملك توت عنخ آمون المحنطة: الكبد والرئتان والمعدة والأمعاء.

لكل تجويف غطاء على شكل رأس الملك، وفي أركان الصندوق الأربعة المعبودات الحاميات إيزيس ونفتيس ونيت وسرقت. وكان موضوعًا داخل مقصورة خشبية مذهّبة.""", """An Egyptian alabaster (calcite) chest with four compartments that held Tutankhamun's embalmed liver, lungs, stomach and intestines.

Each compartment has a stopper shaped as the king's head. The goddesses Isis, Nephthys, Neith and Serket guard the four corners. The chest stood inside a gilded wooden shrine."""),
"Q1347779": ("""تمثال صغير من العاج ارتفاعه حوالي 7.5 سم، يصور الملك خوفو جالسًا على العرش بالتاج الأحمر، ومكتوب عليه اسمه الحوري.

عثر عليه عالم الآثار فلندرز بتري في أبيدوس سنة 1903. ورغم أن خوفو بنى الهرم الأكبر، فهذا أشهر تمثال كامل معروف له. ويناقش بعض العلماء هل صُنع في عهده أم في عصر لاحق.""", """An ivory statuette about 7.5 cm high showing King Khufu enthroned, wearing the Red Crown and labelled with his Horus name.

Flinders Petrie found it at Abydos in 1903. Although Khufu built the Great Pyramid, this is his best-known complete statue. Some scholars debate whether it was made in his reign or later."""),
"Q3349925": ("""لوحة جدارية تصور ستة من الإوز بين النباتات، بألوان طبيعية ودقة مذهلة في رسم الريش.

كانت جزءًا من مصطبة الأمير نفر ماعت وزوجته إيتت في ميدوم، من بداية الأسرة الرابعة قبل حوالي 4600 سنة، واكتشفت في القرن التاسع عشر.

تعتبر من روائع التصوير في الدولة القديمة.""", """A wall painting of six geese among plants, in natural colours with remarkably fine detail in the feathers.

It was part of the mastaba of Prince Nefermaat and his wife Itet at Meidum, early 4th Dynasty, about 4,600 years ago, and was discovered in the nineteenth century.

It is considered a masterpiece of Old Kingdom painting."""),
"Q28670005": ("""تمثال من الحجر الجيري بالحجم الطبيعي للملك زوسر من الأسرة الثالثة، ومن أقدم التماثيل الملكية الكبيرة في مصر.

يظهر الملك جالسًا بعباءة طويلة، وعلى رأسه غطاء فوق شعر مستعار كثيف. وكانت عيناه مطعّمتين ثم فُقدتا.

وُجد داخل سرداب بجوار الهرم المدرج في سقارة، وهو أول هرم في مصر، بناه المهندس إيمحتب. وفي الموقع الآن نسخة منه.""", """A life-size limestone statue of King Djoser of the 3rd Dynasty, one of Egypt's earliest large royal statues.

He sits wrapped in a long cloak, with a headcloth over a heavy wig. The inlaid eyes are now lost.

It was found in a serdab beside the Step Pyramid at Saqqara, Egypt's first pyramid, built by the architect Imhotep. A copy stands there today."""),
}
for _id, (_ar, _en) in FULL.items():
    CONTENT[_id] = (CONTENT[_id][0], _ar, _en)

# باقي القطع الـ 19
MORE = {
"Q126031389": ("تمثال من حجر داكن مصقول للملك تحتمس الثالث، أحد أعظم ملوك الأسرة 18 الذي قاد حملات كثيرة ووسّع حدود مصر.\n\nيظهر الملك شابًا بملامح هادئة. عُثر عليه في خبيئة الكرنك، وهي حفرة دُفنت فيها تماثيل كثيرة من المعبد.", "A polished dark stone statue of Thutmose III, a great 18th Dynasty warrior king who widened Egypt's borders.\n\nHe is shown youthful and calm. It was found in the Karnak cachette, a pit where many temple statues had been buried."),
"Q30881023": ("تمثال من الألباستر المصري يجمع المعبود سوبك، برأس التمساح، والملك أمنحتب الثالث الذي يظهر أصغر حجمًا بجواره.\n\nيعبر المشهد عن حماية المعبود للملك. عُثر عليه في ستينيات القرن العشرين قرب الأقصر.", "An Egyptian alabaster group of the crocodile-headed god Sobek with King Amenhotep III, who is shown smaller beside him.\n\nIt expresses the god's protection of the king and was found near Luxor in the 1960s."),
"Q489354": ("لوحة صغيرة من الخشب الملون للكاهن عنخ إف إن خنسو، كاهن المعبود مونتو في طيبة، من أواخر الأسرة 25 أو أوائل 26.\n\nيظهر فيها وهو يقدم القرابين للمعبود، وتحت سماء ممثلة بالمعبودة نوت، ومعها نصوص دينية.", "A small painted wooden stela of Ankh-ef-en-Khonsu, a priest of Montu at Thebes, late 25th or early 26th Dynasty.\n\nHe makes offerings before the god beneath the sky goddess Nut, with religious texts."),
"Q6076694": ("قمة هرم من الجرانيت الأسود للملك أمنمحات الثالث من الأسرة 12، وُجدت بجوار هرمه في دهشور.\n\nنُقش عليها قرص الشمس المجنح وعينان ترمزان لرؤية الملك لشروق الشمس، مع اسمه وألقابه.", "A black granite capstone of Amenemhat III, 12th Dynasty, found beside his pyramid at Dahshur.\n\nIt carries a winged sun disk, a pair of eyes so the king can see the sunrise, and his names."),
"Q21082769": ("تمثال من الخشب للملك حور من الأسرة 13، وُجد في مقبرته بدهشور داخل ناووس خشبي.\n\nفوق رأسه ذراعان مرفوعتان، علامة الكا أي القرين، وعيناه مطعمتان فتبدوان حيتين.", "A wooden statue of King Hor of the 13th Dynasty, found inside a wooden shrine in his tomb at Dahshur.\n\nThe raised arms on his head are the sign of the ka, and his inlaid eyes look strikingly alive."),
"Q130250337": ("مومياء الملك أحمس الأول، مؤسس الأسرة 18 وبداية الدولة الحديثة، وهو الذي أكمل طرد الهكسوس من مصر.\n\nنقلها الكهنة قديمًا لحمايتها من اللصوص، وعُثر عليها في خبيئة الدير البحري سنة 1881.", "The mummy of Ahmose I, founder of the 18th Dynasty and the New Kingdom, who completed the expulsion of the Hyksos.\n\nAncient priests moved it to protect it from robbers, and it was found in the Deir el-Bahari cache in 1881."),
"Q130492322": ("تمثال ضخم من الحجر الرملي من معبد آتون الذي بناه أخناتون في شرق الكرنك.\n\nملامحه من أسلوب العمارنة: وجه طويل وشفتان ممتلئتان وجسم غير تقليدي. ويختلف العلماء هل يمثل أخناتون أم نفرتيتي.", "A sandstone colossus from the Aten temple Akhenaten built at East Karnak.\n\nIt shows the Amarna style, with a long face, full lips and an unusual body. Scholars debate whether it is Akhenaten or Nefertiti."),
"Q28670007": ("تمثال جالس للملك خع سخموي، آخر ملوك الأسرة الثانية، عُثر عليه في هيراكونبوليس.\n\nيلبس التاج الأبيض وعباءة طويلة، وعلى قاعدته رسوم لأعداء مهزومين. وهو من أقدم التماثيل الملكية المعروفة.", "A seated statue of Khasekhemwy, last king of the 2nd Dynasty, found at Hierakonpolis.\n\nHe wears the White Crown and a long cloak, with fallen enemies drawn on the base. It is one of the earliest known royal statues."),
"Q41871970": ("حجر القمة لهرم الملك خنجر من الأسرة 13 في جنوب سقارة.\n\nعُثر عليه مكسورًا وأعيد تجميعه، وعليه نقوش دينية واسم الملك.", "The capstone of the pyramid of King Khendjer, 13th Dynasty, at South Saqqara.\n\nIt was found broken and reassembled, and carries religious scenes and the king's name."),
"Q48801858": ("قناع من الكارتوناج المذهّب لتويا، زوجة يويا ووالدة الملكة تي.\n\nعيناه مطعمتان وعليه قلادة عريضة. وُجد في مقبرتهما بوادي الملوك التي اكتشفت سنة 1905 وكانت غنية بمحتوياتها.", "A gilded cartonnage mask of Tjuyu, wife of Yuya and mother of Queen Tiye.\n\nIt has inlaid eyes and a broad collar. It came from their richly furnished tomb in the Valley of the Kings, found in 1905."),
"Q126031406": ("تابوت حجري يرتبط بالملكة تاوسرت، إحدى النساء القليلات اللاتي حكمن مصر، في نهاية الأسرة 19.\n\nكان التابوت يحمي جسد صاحبه ويحمل صورًا ونصوصًا لحمايته في العالم الآخر.", "A stone sarcophagus associated with Queen Twosret, one of the few women to rule Egypt, at the end of the 19th Dynasty.\n\nA sarcophagus protected the body and carried images and texts for the afterlife."),
"Q67508087": ("كرسي من خشب الأبنوس المطعّم بالعاج من مقبرة توت عنخ آمون.\n\nيدل على مهارة النجارين في التطعيم وعلى قيمة الخامتين، وكانتا تُجلبان من مناطق جنوب مصر.", "A chair of ebony inlaid with ivory from Tutankhamun's tomb.\n\nIt shows the carpenters' skill at inlay. Both materials were prized imports from lands south of Egypt."),
"Q1054563": ("قائمة ملوك منقوشة على حجر من مقبرة تونري في سقارة، من عهد رمسيس الثاني.\n\nتسجل عشرات أسماء الملوك السابقين داخل خراطيش، وتساعد العلماء في ترتيب تاريخ مصر، مع إغفال بعض الحكام.", "A king list carved in the tomb of Tjuneroy at Saqqara, reign of Ramesses II.\n\nIt records dozens of earlier kings in cartouches and helps scholars order Egyptian history, though some rulers are left out."),
"Q125611734": ("مجموعة من 40 تمثالًا خشبيًا صغيرًا لرماة نوبيين يسيرون في صفوف، يحمل كل منهم قوسه وسهامه.\n\nوُجدت في مقبرة مسحتي بأسيوط، وتعطينا صورة عن الجيوش المحلية في بداية الدولة الوسطى.", "A group of 40 small wooden Nubian archers marching in ranks with bows and arrows.\n\nFound in the tomb of Mesehti at Asyut, it shows what local armies looked like in the early Middle Kingdom."),
"Q126031393": ("تمثال واقف للملك أمنمحات الثالث من الأسرة 12، وكان عهده طويلًا ومزدهرًا، واهتم بمشروعات الري في الفيوم.\n\nتتميز تماثيله بوجه واقعي وملامح جادة.", "A standing statue of Amenemhat III of the 12th Dynasty, whose long, prosperous reign included irrigation works in the Faiyum.\n\nHis portraits are known for realistic, serious features."),
"Q67400580": ("صدرية على شكل عقاب ناشر جناحيه، كانت توضع على الصدر للحماية.\n\nالعقاب رمز المعبودة نخبت حامية الصعيد والملك، وظهر كثيرًا في الحلي الملكية.", "A pectoral shaped as a vulture with spread wings, worn on the chest for protection.\n\nThe vulture stands for Nekhbet, protector of Upper Egypt and the king, and is common in royal jewellery."),
"Q55633932": ("تمثال من الحجر للملك نفر إف رع من الأسرة الخامسة، عُثر عليه في مجموعته الجنائزية بأبو صير.\n\nيقف خلف رأسه صقر يمثل حورس ويحيطه بجناحيه، في إشارة إلى حماية المعبود للملك.", "A stone statue of King Neferefre of the 5th Dynasty, from his funerary complex at Abusir.\n\nA falcon of Horus spreads its wings behind his head, showing divine protection."),
"Q63876260": ("صدرية على شكل الصقر حورس يعلو رأسه قرص الشمس.\n\nارتبط حورس بالملكية، وكانت مثل هذه الحلي تعبر عن الحماية وتجدد الحياة مع شروق الشمس.", "A pectoral shaped as the falcon Horus with a sun disk above his head.\n\nHorus was tied to kingship, and such jewels expressed protection and renewal with the rising sun."),
"Q125997749": ("تمثال كتلة للمسؤول نسباقاشوتي، يظهر فيه جالسًا على الأرض وركبتاه مضمومتان تحت ثوبه فيأخذ الجسم شكل مكعب.\n\nكان هذا الطراز شائعًا في المعابد، وسطوحه الواسعة تسمح بكتابة الأدعية والألقاب.", "A block statue of the official Nespaqashuty, squatting with knees drawn up under his cloak so the body forms a cube.\n\nThe type was common in temples, and its broad surfaces held prayers and titles."),
}
for _id, (_ar, _en) in MORE.items():
    CONTENT[_id] = (CONTENT[_id][0], _ar, _en)

# صفحة موسعة: أقسام (عنوان، [(سؤال أو عنصر، شرح)]) وقطع مرتبطة
EXTRA = {"Q9048095": {
"related": ["Q6140995", "Q136723428", "Q67508087"],
"ar": [
 ("أسئلة بيسألها الزوار", [
  ("ليه عملوا القناع؟", "عشان يحمي رأس الملك، ويبقى له وجه تتعرف عليه روحه في العالم الآخر."),
  ("ليه من الذهب؟", "المصري القديم اعتبر الذهب جسد المعبودات، لأنه لا يصدأ ولا يفقد لمعانه."),
  ("اتلقى إمتى وفين؟", "في مقبرته بوادي الملوك (رقم 62). المقبرة اكتشفت سنة 1922، ووصل كارتر للقناع سنة 1925."),
  ("هل الدقن وقعت فعلًا؟", "أيوه، انفصلت سنة 2014 أثناء التعامل مع القناع واتلزقت بشكل غلط، ثم رُمم ترميمًا علميًا سنة 2015.")]),
 ("معنى الرموز", [
  ("النمس", "غطاء الرأس المخطط، وكان خاصًا بالملوك."),
  ("الكوبرا والعقاب", "واچيت حامية الدلتا ونخبت حامية الصعيد: الملك يحكم الأرضين."),
  ("اللحية المعقوفة", "لحية المعبود أوزير، إشارة إلى أن الملك اتحد به بعد الموت."),
  ("القلادة العريضة", "صفوف من الأحجار والزجاج الملون، وتنتهي برأسي صقر."),
  ("النص على الظهر", "تعويذة من كتاب الموتى لحماية أجزاء الرأس.")]),
 ("الملك وعصره", [
  ("حوالي 1332 ق.م", "تولى الحكم وهو طفل بعد فترة أخناتون."),
  ("أثناء حكمه", "عادت عبادة آمون، وتغير اسمه من توت عنخ آتون إلى توت عنخ آمون."),
  ("حوالي 1323 ق.م", "توفي وعمره حوالي 19 سنة.")])],
"en": [
 ("Visitors ask", [
  ("Why was the mask made?", "To protect the king's head and give his spirit a face to recognise in the afterlife."),
  ("Why gold?", "Egyptians saw gold as the flesh of the gods, because it does not tarnish."),
  ("When and where was it found?", "In tomb KV62 in the Valley of the Kings. The tomb was found in 1922 and Carter reached the mask in 1925."),
  ("Did the beard really fall off?", "Yes. It came off in 2014, was glued badly, and was properly restored in 2015.")]),
 ("What the symbols mean", [
  ("Nemes", "The striped headcloth worn by kings."),
  ("Cobra and vulture", "Wadjet of the Delta and Nekhbet of Upper Egypt: the king rules both lands."),
  ("Curved beard", "The beard of Osiris, with whom the dead king was united."),
  ("Broad collar", "Rows of coloured stones and glass ending in falcon heads."),
  ("Text on the back", "A spell from the Book of the Dead protecting the parts of the head.")]),
 ("The king and his time", [
  ("About 1332 BC", "He became king as a child, after Akhenaten's era."),
  ("During his reign", "The worship of Amun returned and Tutankhaten became Tutankhamun."),
  ("About 1323 BC", "He died aged about 19.")])]}}

# آثار مضافة: id: (الاسم عربي، الاسم إنجليزي، المكان، الوصف عربي، الوصف إنجليزي)
NEW = {
"N01": ("حجر رشيد", "Rosetta Stone", "British Museum", "حجر من الجرانوديوريت عليه مرسوم لبطلميوس الخامس سنة 196 ق.م، مكتوب بالهيروغليفية والديموطيقية واليونانية.\n\nعثر عليه جنود الحملة الفرنسية في رشيد سنة 1799، وكان مفتاح شامبليون لفك رموز الهيروغليفية سنة 1822.", "A granodiorite stela with a decree of Ptolemy V from 196 BC in hieroglyphic, Demotic and Greek.\n\nFrench soldiers found it at Rashid in 1799, and it was key to Champollion's decipherment in 1822."),
"N02": ("تمثال رأس نفرتيتي", "Bust of Nefertiti", "Neues Museum Berlin", "تمثال نصفي ملون لزوجة أخناتون، من ورشة النحات تحتمس في تل العمارنة بالمنيا.\n\nاكتشفته بعثة ألمانية سنة 1912، وتطالب جهات مصرية بعودته.", "A painted bust of Akhenaten's queen from the workshop of the sculptor Thutmose at Amarna in Minya.\n\nA German team found it in 1912, and Egyptian voices have called for its return."),
"N03": ("أبو الهول", "Great Sphinx", "Giza", "تمثال بجسم أسد ورأس ملك، منحوت من صخر هضبة الجيزة، وينسب غالبًا للملك خفرع.", "A lion with a king's head carved from the Giza bedrock, usually attributed to Khafre."),
"N04": ("الهرم الأكبر", "Great Pyramid", "Giza", "هرم الملك خوفو من الأسرة الرابعة، كان ارتفاعه حوالي 146 مترًا، وهو الباقي من عجائب العالم القديم السبع.", "Khufu's 4th Dynasty pyramid, originally about 146 m high, the surviving wonder of the ancient Seven."),
"N05": ("معبد أبو سمبل", "Abu Simbel", "Abu Simbel", "معبد منحوت في الصخر لرمسيس الثاني، نُقل في الستينيات لإنقاذه من مياه السد العالي.", "A rock-cut temple of Ramesses II, moved in the 1960s to save it from the waters of the High Dam."),
"N06": ("معبد الكرنك", "Karnak Temple", "Luxor", "مجمع معابد ضخم لآمون رع أضاف إليه ملوك كثيرون، وأشهر ما فيه صالة الأعمدة بـ134 عمودًا.", "A vast temple complex of Amun-Re built by many kings, famous for its hall of 134 columns."),
"N07": ("معبد حتشبسوت", "Temple of Hatshepsut", "Luxor", "معبد جنائزي من ثلاثة طوابق في الدير البحري للملكة حتشبسوت.", "The queen's terraced mortuary temple at Deir el-Bahari."),
"N08": ("الكاتب المصري", "The Seated Scribe", "Louvre", "تمثال ملون لكاتب جالس من الدولة القديمة، مشهور بعينيه المطعمتين، من سقارة.", "A painted Old Kingdom statue of a seated scribe from Saqqara, famous for its inlaid eyes."),
"N09": ("تمثالا رع حتب ونفرت", "Rahotep and Nofret", "Egyptian Museum", "تمثالان ملونان من ميدوم من بداية الأسرة الرابعة، ألوانهما محفوظة بشكل مدهش.", "Two painted early 4th Dynasty statues from Meidum with remarkably preserved colours."),
"N10": ("تمثال خفرع", "Statue of Khafre", "Egyptian Museum", "تمثال جالس للملك خفرع من حجر الديوريت، ويحيط الصقر حورس برأسه من الخلف.", "A seated diorite statue of Khafre with the Horus falcon embracing his head."),
"N11": ("ثالوث منكاورع", "Menkaure Triad", "Egyptian Museum", "مجموعة منحوتة تظهر الملك منكاورع مع المعبودة حتحور ومعبودة أحد الأقاليم.", "A group showing Menkaure with the goddess Hathor and a goddess of a province."),
"N12": ("معبد دندرة", "Dendera Temple", "Dendera", "معبد المعبودة حتحور بقنا، من العصر البطلمي والروماني، مشهور بألوان سقفه.", "The Ptolemaic and Roman temple of Hathor near Qena, known for its painted ceilings."),
}
SITES_AR.update({"British Museum": "المتحف البريطاني (لندن)", "Neues Museum Berlin": "المتحف الجديد (برلين)", "Louvre": "متحف اللوفر (باريس)", "Giza": "الجيزة", "Abu Simbel": "أبو سمبل", "Luxor": "الأقصر", "Dendera": "دندرة"})
