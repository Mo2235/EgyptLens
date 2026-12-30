import 'dart:convert';
import 'dart:io';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_tts/flutter_tts.dart';
import 'package:http/http.dart' as http;
import 'package:image_picker/image_picker.dart';
import 'package:shared_preferences/shared_preferences.dart';

final lang = ValueNotifier('ar');
String t(String ar, String en) => lang.value == 'ar' ? ar : en;
String server = '';
String? token;

const gold = Color(0xFFD9A93F), navy = Color(0xFF0B1B3A), card = Color(0xFF17305C), lapis = Color(0xFF1F4FA3);

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  server = (await SharedPreferences.getInstance()).getString('server') ?? '';
  runApp(ValueListenableBuilder(
    valueListenable: lang,
    builder: (_, l, __) => MaterialApp(
      title: 'EgyptLens',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: gold, brightness: Brightness.dark)
            .copyWith(primary: gold, onPrimary: navy, surface: navy),
        scaffoldBackgroundColor: navy,
        inputDecorationTheme: const InputDecorationTheme(
            filled: true, fillColor: card,
            border: OutlineInputBorder(borderRadius: BorderRadius.all(Radius.circular(16)), borderSide: BorderSide.none)),
        filledButtonTheme: FilledButtonThemeData(style: FilledButton.styleFrom(minimumSize: const Size.fromHeight(54))),
      ),
      builder: (_, child) => Directionality(
          textDirection: l == 'ar' ? TextDirection.rtl : TextDirection.ltr, child: child!),
      home: const LoginPage(),
    ),
  ));
}

Future<dynamic> api(String method, String path, {Object? body, String? image}) async {
  final uri = Uri.parse('$server$path');
  final http.BaseRequest req;
  if (image != null) {
    req = http.MultipartRequest(method, uri)
      ..files.add(await http.MultipartFile.fromPath('file', image));
  } else {
    final r = http.Request(method, uri);
    if (body is Map<String, String>) {
      r.bodyFields = body;
    } else if (body != null) {
      r.headers['Content-Type'] = 'application/json';
      r.body = body as String;
    }
    req = r;
  }
  if (token != null) req.headers['Authorization'] = 'Bearer $token';
  final res = await http.Response.fromStream(
      await req.send().timeout(const Duration(seconds: 60)));
  final data = res.body.isEmpty ? null : jsonDecode(utf8.decode(res.bodyBytes));
  if (res.statusCode >= 400) {
    throw data is Map ? '${res.statusCode}: ${data['detail']}' : '${res.statusCode}';
  }
  return data;
}

Future<void> guard(BuildContext context, Future<void> Function() action) async {
  try {
    await action();
  } catch (e) {
    if (context.mounted) say(context, '$e');
  }
}

void say(BuildContext c, String m) =>
    ScaffoldMessenger.of(c).showSnackBar(SnackBar(content: Text(m)));

void go(BuildContext c, Widget page) =>
    Navigator.push(c, MaterialPageRoute(builder: (_) => page));

Widget langButton() => TextButton(
    onPressed: () => lang.value = lang.value == 'ar' ? 'en' : 'ar',
    child: Text(t('English', 'عربي')));

// شريط دهبي وأزرق زي غطاء رأس الملك
class Nemes extends StatelessWidget implements PreferredSizeWidget {
  const Nemes({super.key});
  @override
  Size get preferredSize => const Size.fromHeight(10);
  @override
  Widget build(BuildContext context) => SizedBox(
      height: 10,
      child: Row(children: [for (var i = 0; i < 40; i++) Expanded(child: ColoredBox(color: i.isEven ? gold : lapis, child: const SizedBox.expand()))]));
}

// خلفية: قرص الشمس وتلات أهرامات
class Desert extends CustomPainter {
  @override
  void paint(Canvas c, Size s) {
    c.drawCircle(Offset(s.width * .78, s.height * .16), s.width * .09, Paint()..color = gold.withAlpha(60));
    void pyramid(double x, double w, double h, int alpha) {
      final base = s.height;
      c.drawPath(Path()..moveTo(x - w / 2, base)..lineTo(x, base - h)..lineTo(x + w / 2, base)..close(),
          Paint()..color = gold.withAlpha(alpha));
      c.drawPath(Path()..moveTo(x, base - h)..lineTo(x + w / 2, base)..lineTo(x + w * .12, base)..close(),
          Paint()..color = Colors.black.withAlpha(50));
    }
    pyramid(s.width * .2, s.width * .6, s.height * .2, 35);
    pyramid(s.width * .82, s.width * .5, s.height * .15, 30);
    pyramid(s.width * .52, s.width * .8, s.height * .27, 45);
  }

  @override
  bool shouldRepaint(covariant CustomPainter old) => false;
}

Widget desert(Widget child) => CustomPaint(painter: Desert(), child: SizedBox.expand(child: child));

// خرطوش ملكي حوالين العنوان
Widget cartouche(String text, {double size = 26}) => Center(
    child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 28, vertical: 10),
        decoration: BoxDecoration(
            color: card,
            border: Border.all(color: gold, width: 3),
            borderRadius: BorderRadius.circular(60)),
        child: Text(text, textAlign: TextAlign.center,
            style: TextStyle(fontSize: size, fontWeight: FontWeight.w900, color: gold))));

// عرض محتوى في النص بعرض مناسب للتابلت
Widget centered(Widget child) =>
    Center(child: ConstrainedBox(constraints: const BoxConstraints(maxWidth: 520), child: child));

Widget tile(String title, String sub, VoidCallback onTap) => Padding(
    padding: const EdgeInsets.only(bottom: 10),
    child: Material(
        color: card,
        borderRadius: BorderRadius.circular(18),
        clipBehavior: Clip.antiAlias,
        child: ListTile(
            contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 6),
            leading: const CircleAvatar(backgroundColor: navy, child: Icon(Icons.account_balance, color: gold)),
            title: Text(title, style: const TextStyle(fontWeight: FontWeight.bold)),
            subtitle: sub.isEmpty ? null : Text(sub),
            trailing: const Icon(Icons.chevron_right, color: gold),
            onTap: onTap)));

class LoginPage extends StatefulWidget {
  const LoginPage({super.key});
  @override
  State<LoginPage> createState() => _LoginState();
}

class _LoginState extends State<LoginPage> {
  final email = TextEditingController();
  final password = TextEditingController();
  bool busy = false, register = false;

  Future<void> settings() async {
    final url = TextEditingController(text: server);
    final value = await showDialog<String>(
        context: context,
        builder: (c) => AlertDialog(
              title: Text(t('رابط السيرفر', 'Server URL')),
              content: TextField(controller: url, textDirection: TextDirection.ltr),
              actions: [TextButton(onPressed: () => Navigator.pop(c, url.text), child: Text(t('حفظ', 'Save')))],
            ));
    if (value == null) return;
    server = value.trim().replaceAll(RegExp(r'/+$'), '');
    (await SharedPreferences.getInstance()).setString('server', server);
  }

  Future<String?> ask(String title, {bool secret = false}) {
    final input = TextEditingController();
    return showDialog<String>(
        context: context,
        builder: (c) => AlertDialog(
              title: Text(title),
              content: TextField(controller: input, obscureText: secret),
              actions: [TextButton(onPressed: () => Navigator.pop(c, input.text.trim()), child: Text(t('تمام', 'OK')))],
            ));
  }

  Future<void> forgot() async {
    if (!server.startsWith('https://')) await settings();
    if (!mounted || email.text.trim().isEmpty) {
      if (mounted) say(context, t('اكتب إيميلك الأول', 'Enter your email first'));
      return;
    }
    await guard(context, () async {
      await api('POST', '/forgot', body: jsonEncode({'email': email.text.trim()}));
      if (!mounted) return;
      final code = await ask(t('اكتب الكود اللي وصلك على الإيميل', 'Enter the emailed code'));
      if (code == null || !mounted) return;
      final pw = await ask(t('كلمة السر الجديدة (8 على الأقل)', 'New password (8+)'), secret: true);
      if (pw == null) return;
      await api('POST', '/reset', body: jsonEncode({'email': email.text.trim(), 'code': code, 'password': pw}));
      if (mounted) say(context, t('اتغيرت، ادخل بكلمة السر الجديدة', 'Changed, sign in now'));
    });
  }

  Future<void> submit() async {
    if (!server.startsWith('https://')) await settings();
    if (!mounted || !server.startsWith('https://')) return;
    setState(() => busy = true);
    await guard(context, () async {
      if (register) {
        await api('POST', '/register',
            body: jsonEncode({'email': email.text.trim(), 'password': password.text}));
      }
      final r = await api('POST', '/login',
          body: {'username': email.text.trim(), 'password': password.text});
      token = r['access_token'];
      if (mounted) go(context, const Shell());
    });
    if (mounted) setState(() => busy = false);
  }

  @override
  Widget build(BuildContext context) => ValueListenableBuilder(
      valueListenable: lang,
      builder: (context, _, __) => Scaffold(
            appBar: AppBar(backgroundColor: navy, bottom: const Nemes(), actions: [
              langButton(),
              IconButton(onPressed: settings, icon: const Icon(Icons.settings)),
            ]),
            body: desert(centered(ListView(shrinkWrap: true, padding: const EdgeInsets.all(28), children: [
              const Icon(Icons.center_focus_strong, size: 96, color: gold),
              cartouche('EgyptLens', size: 36),
              const SizedBox(height: 10),
              Text(t('صوّر الأثر واعرف حكايته', 'Snap an artifact, hear its story'), textAlign: TextAlign.center),
              const SizedBox(height: 36),
              TextField(controller: email, keyboardType: TextInputType.emailAddress,
                  decoration: InputDecoration(prefixIcon: const Icon(Icons.mail), hintText: t('الإيميل', 'Email'))),
              const SizedBox(height: 12),
              TextField(controller: password, obscureText: true,
                  decoration: InputDecoration(prefixIcon: const Icon(Icons.lock), hintText: t('كلمة السر (8 على الأقل)', 'Password (8+)'))),
              const SizedBox(height: 20),
              if (busy)
                const Center(child: CircularProgressIndicator())
              else
                FilledButton(onPressed: submit, child: Text(register ? t('إنشاء الحساب', 'Create account') : t('دخول', 'Sign in'))),
              TextButton(onPressed: forgot, child: Text(t('نسيت كلمة السر؟', 'Forgot password?'))),
              TextButton(
                  onPressed: () => setState(() => register = !register),
                  child: Text(register ? t('عندي حساب', 'I have an account') : t('حساب جديد', 'New account'))),
            ]))),
          ));
}

class Shell extends StatefulWidget {
  const Shell({super.key});
  @override
  State<Shell> createState() => _ShellState();
}

class _ShellState extends State<Shell> {
  int tab = 0;
  bool busy = false;

  Future<void> scan(ImageSource source) => guard(context, () async {
        final photo = await ImagePicker().pickImage(source: source, maxWidth: 1600, imageQuality: 85);
        if (photo == null) return;
        setState(() => busy = true);
        try {
          final r = await api('POST', '/identify?lang=${lang.value}', image: photo.path);
          if (!mounted) return;
          if (r['recognized'] && r['confident'] != true) {
            showModalBottomSheet(context: context, builder: (c) => ListView(shrinkWrap: true, padding: const EdgeInsets.all(16), children: [
                  Padding(padding: const EdgeInsets.all(8), child: Text(t('مش متأكد، هل هي واحدة من دول؟ لو لأ يبقى مش عندنا لسه', 'Not sure. One of these? If not, we do not have it yet'))),
                  for (final x in r['matches'])
                    tile(x['name'], x['site'] ?? '', () {
                      Navigator.pop(c);
                      guard(context, () async => await api('POST', '/seen/${x['id']}'));
                      go(context, ArtifactPage(x['id'], photo: photo.path));
                    }),
                ]));
          } else if (r['recognized']) {
            go(context, ArtifactPage(r['matches'][0]['id'], photo: photo.path));
          } else {
            say(context, t('مش متعرف على القطعة، قرّب وجرب تاني', 'Not recognized, move closer and retry'));
          }
        } finally {
          if (mounted) setState(() => busy = false);
        }
      });

  Future<void> deleteAccount() async {
    final yes = await showDialog<bool>(
        context: context,
        builder: (c) => AlertDialog(title: Text(t('تمسح الحساب نهائيًا؟', 'Delete account?')), actions: [
              TextButton(onPressed: () => Navigator.pop(c, false), child: Text(t('لا', 'No'))),
              TextButton(onPressed: () => Navigator.pop(c, true), child: Text(t('امسح', 'Delete'))),
            ]));
    if (yes != true || !mounted) return;
    await guard(context, () async {
      await api('DELETE', '/me');
      token = null;
      if (mounted) Navigator.pop(context);
    });
  }

  Widget home() => ListView(padding: const EdgeInsets.all(20), children: [
        cartouche(t('أهلًا بيك في أرض الفراعنة', 'Welcome to the land of pharaohs'), size: 20),
        const SizedBox(height: 12),
        Text(textAlign: TextAlign.center, t('وجّه الكاميرا على قطعة أثرية', 'Point your camera at an artifact')),
        const SizedBox(height: 24),
        Material(
            borderRadius: BorderRadius.circular(32),
            clipBehavior: Clip.antiAlias,
            child: Ink(
                decoration: const BoxDecoration(
                    gradient: LinearGradient(colors: [Color(0xFFF4C96B), Color(0xFFC8861F)])),
                child: InkWell(
                    onTap: busy ? null : () => scan(ImageSource.camera),
                    child: SizedBox(
                        height: 260,
                        child: Column(mainAxisAlignment: MainAxisAlignment.center, children: [
                          if (busy)
                            const CircularProgressIndicator(color: navy)
                          else
                            const Icon(Icons.photo_camera, size: 88, color: navy),
                          const SizedBox(height: 14),
                          Text(busy ? t('بنتعرف…', 'Identifying…') : t('صوّر قطعة', 'Scan an artifact'),
                              style: const TextStyle(fontSize: 24, fontWeight: FontWeight.bold, color: navy)),
                        ]))))),
        const SizedBox(height: 14),
        FilledButton.tonalIcon(
            onPressed: busy ? null : () => scan(ImageSource.gallery),
            icon: const Icon(Icons.photo_library),
            label: Text(t('اختار من المعرض', 'Choose from gallery'))),
      ]);

  @override
  Widget build(BuildContext context) => ValueListenableBuilder(
      valueListenable: lang,
      builder: (context, l, __) {
        const paths = ['', '', '/artifacts', '/favorites', '/history'];
        return Scaffold(
          appBar: AppBar(
              backgroundColor: navy,
              bottom: const Nemes(),
              title: const Text('EgyptLens', style: TextStyle(color: gold, fontWeight: FontWeight.bold)),
              actions: [
                langButton(),
                PopupMenuButton(itemBuilder: (_) => [
                      PopupMenuItem(onTap: () { token = null; Navigator.pop(context); }, child: Text(t('خروج', 'Sign out'))),
                      PopupMenuItem(onTap: deleteAccount, child: Text(t('مسح الحساب', 'Delete account'))),
                    ]),
              ]),
          body: desert(centered(tab == 0 ? home() : tab == 1 ? JourneyPage(key: ValueKey(l)) : ListPage(paths[tab], key: ValueKey('$tab$l')))),
          bottomNavigationBar: NavigationBar(
              backgroundColor: card,
              selectedIndex: tab,
              onDestinationSelected: (i) => setState(() => tab = i),
              destinations: [
                NavigationDestination(icon: const Icon(Icons.home), label: t('الرئيسية', 'Home')),
                NavigationDestination(icon: const Icon(Icons.map), label: t('رحلتي', 'My tour')),
                NavigationDestination(icon: const Icon(Icons.search), label: t('استكشف', 'Explore')),
                NavigationDestination(icon: const Icon(Icons.favorite), label: t('المفضلة', 'Favorites')),
                NavigationDestination(icon: const Icon(Icons.history), label: t('السجل', 'History')),
              ]),
        );
      });
}

class JourneyPage extends StatefulWidget {
  const JourneyPage({super.key});
  @override
  State<JourneyPage> createState() => _JourneyState();
}

class _JourneyState extends State<JourneyPage> {
  String site = 'Grand Egyptian Museum';
  int minutes = 60;
  List items = [];

  @override
  void initState() {
    super.initState();
    load();
  }

  Future<void> load() => guard(context, () async {
        final r = await api('GET', '/journey?site=${Uri.encodeQueryComponent(site)}&minutes=$minutes&lang=${lang.value}');
        if (mounted) setState(() => items = r);
      });

  Future<void> share() async {
    final seen = items.where((a) => a['seen']).map((a) => '✓ ${a['name']}').join('\n');
    await Clipboard.setData(ClipboardData(text: '${t('رحلتي مع EgyptLens', 'My EgyptLens tour')}\n$seen'));
    if (mounted) say(context, t('الملخص اتنسخ، الصقه في أي شات', 'Summary copied, paste it anywhere'));
  }

  @override
  Widget build(BuildContext context) {
    final done = items.where((a) => a['seen']).length;
    return ListView(padding: const EdgeInsets.all(16), children: [
      DropdownButtonFormField<String>(
          value: site,
          items: [
            DropdownMenuItem(value: 'Grand Egyptian Museum', child: Text(t('المتحف المصري الكبير', 'Grand Egyptian Museum'))),
            DropdownMenuItem(value: 'Egyptian Museum', child: Text(t('المتحف المصري بالتحرير', 'Egyptian Museum'))),
            DropdownMenuItem(value: 'Luxor Museum', child: Text(t('متحف الأقصر', 'Luxor Museum'))),
          ],
          onChanged: (v) {
            site = v!;
            load();
          }),
      const SizedBox(height: 10),
      Wrap(spacing: 8, children: [
        for (final m in [30, 60, 120])
          ChoiceChip(label: Text(t('$m دقيقة', '$m min')), selected: minutes == m, onSelected: (_) {
            setState(() => minutes = m);
            load();
          }),
      ]),
      const SizedBox(height: 14),
      LinearProgressIndicator(value: items.isEmpty ? 0 : done / items.length, minHeight: 10, borderRadius: BorderRadius.circular(8)),
      Padding(padding: const EdgeInsets.symmetric(vertical: 8), child: Text(t('شفت $done من ${items.length}', 'Seen $done of ${items.length}'))),
      for (final a in items)
        Card(color: card, child: ListTile(
            leading: Icon(a['seen'] ? Icons.verified : Icons.radio_button_unchecked, color: gold, size: 32),
            title: Text(a['name']),
            onTap: () => go(context, ArtifactPage(a['id'])))),
      TextButton.icon(onPressed: load, icon: const Icon(Icons.refresh), label: Text(t('تحديث', 'Refresh'))),
      if (done > 0) FilledButton.icon(onPressed: share, icon: const Icon(Icons.share), label: Text(t('شارك رحلتي', 'Share my tour'))),
    ]);
  }
}

class ListPage extends StatefulWidget {
  final String path;
  const ListPage(this.path, {super.key});
  @override
  State<ListPage> createState() => _ListState();
}

class _ListState extends State<ListPage> {
  List items = [];

  @override
  void initState() {
    super.initState();
    load('');
  }

  Future<void> load(String q) => guard(context, () async {
        final r = await api('GET', '${widget.path}?lang=${lang.value}&q=${Uri.encodeQueryComponent(q)}');
        if (mounted) setState(() => items = r);
      });

  @override
  Widget build(BuildContext context) => ListView(padding: const EdgeInsets.all(16), children: [
        if (widget.path == '/artifacts') ...[
          TextField(onSubmitted: load, textInputAction: TextInputAction.search,
              decoration: InputDecoration(prefixIcon: const Icon(Icons.search), hintText: t('دوّر باسم القطعة', 'Search by name'))),
          const SizedBox(height: 14),
        ],
        if (items.isEmpty)
          Padding(padding: const EdgeInsets.all(40), child: Text(t('مفيش حاجة هنا لسه', 'Nothing here yet'), textAlign: TextAlign.center)),
        for (final a in items) tile(a['name'], a['site'] ?? '', () => go(context, ArtifactPage(a['id']))),
      ]);
}

class ArtifactPage extends StatefulWidget {
  final String id;
  final String? photo;
  const ArtifactPage(this.id, {this.photo, super.key});
  @override
  State<ArtifactPage> createState() => _ArtifactState();
}

class _ArtifactState extends State<ArtifactPage> {
  final tts = FlutterTts();
  Map? a;

  @override
  void initState() {
    super.initState();
    guard(context, () async {
      final r = await api('GET', '/artifacts/${widget.id}?lang=${lang.value}');
      if (mounted) setState(() => a = r);
    });
  }

  @override
  void dispose() {
    tts.stop();
    super.dispose();
  }

  Future<void> speak() async {
    final text = '${a!['name']}. ${a!['history']}';
    await tts.setLanguage(RegExp(r'[\u0600-\u06FF]').hasMatch(text) ? 'ar' : 'en-US');
    await tts.speak(text);
  }

  Future<void> report() async {
    final input = TextEditingController();
    final text = await showDialog<String>(
        context: context,
        builder: (c) => AlertDialog(
              title: Text(t('بلّغ عن معلومة غلط', 'Report a problem')),
              content: TextField(controller: input, maxLength: 2000, maxLines: 3),
              actions: [TextButton(onPressed: () => Navigator.pop(c, input.text), child: Text(t('إرسال', 'Send')))],
            ));
    if (text == null || text.trim().length < 3 || !mounted) return;
    await guard(context, () async {
      await api('POST', '/artifacts/${widget.id}/feedback', body: jsonEncode({'report': text}));
      if (mounted) say(context, t('وصلنا', 'Sent'));
    });
  }

  @override
  Widget build(BuildContext context) => Scaffold(
        appBar: AppBar(backgroundColor: navy, bottom: const Nemes(), actions: [
          IconButton(
              icon: const Icon(Icons.favorite_border, color: gold),
              onPressed: () => guard(context, () async {
                    await api('PUT', '/favorites/${widget.id}');
                    if (context.mounted) say(context, t('اتحفظت في المفضلة', 'Saved'));
                  })),
          IconButton(icon: const Icon(Icons.flag_outlined), onPressed: report),
        ]),
        floatingActionButton: a == null
            ? null
            : FloatingActionButton.extended(onPressed: speak, icon: const Icon(Icons.volume_up), label: Text(t('اسمع الحكاية', 'Listen'))),
        body: a == null
            ? const Center(child: CircularProgressIndicator())
            : centered(ListView(padding: const EdgeInsets.fromLTRB(20, 0, 20, 100), children: [
                if (widget.photo != null)
                  ClipRRect(borderRadius: BorderRadius.circular(24),
                      child: Image.file(File(widget.photo!), height: 300, width: double.infinity, fit: BoxFit.cover)),
                const SizedBox(height: 18),
                cartouche(a!['name']),
                const SizedBox(height: 8),
                if (a!['site'] != null)
                  Align(alignment: AlignmentDirectional.centerStart,
                      child: Chip(avatar: const Icon(Icons.place, size: 18), label: Text(a!['site']))),
                const SizedBox(height: 12),
                Container(
                    padding: const EdgeInsets.all(18),
                    decoration: BoxDecoration(color: card, borderRadius: BorderRadius.circular(20)),
                    child: Text(a!['history'] == '' ? t('الوصف لسه متضافش', 'No description yet') : a!['history'],
                        style: const TextStyle(fontSize: 17, height: 1.8))),
                for (final sec in a!['sections'] ?? []) ...[
                  const SizedBox(height: 20),
                  Text(sec['title'], style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: gold)),
                  for (final item in sec['items'])
                    Card(color: card, child: ExpansionTile(
                        shape: const Border(),
                        title: Text(item['q']),
                        children: [Padding(padding: const EdgeInsets.all(16),
                            child: Text(item['a'], style: const TextStyle(height: 1.7)))])),
                ],
                if ((a!['related'] ?? []).isNotEmpty) ...[
                  const SizedBox(height: 20),
                  Text(t('شوف كمان', 'See also'), style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: gold)),
                  const SizedBox(height: 10),
                  for (final r in a!['related']) tile(r['name'], r['site'] ?? '', () => go(context, ArtifactPage(r['id']))),
                ],
              ])),
      );
}
