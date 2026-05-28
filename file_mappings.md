# توثيق مسارات ملفات ترجمة لعبة Factorio

يحتوي هذا الملف على توثيق شامل وخريطة لمسارات جميع ملفات الترجمة الخاصة بلعبة **Factorio** (النسخة 2.0+ وتوسعة Space Age). تم تنظيم هذا التوثيق لتمكيننا في المستقبل من كتابة سكربت أوتوماتيكي يقوم بحقن (Inject) جميع ملفات الترجمة بعد تعديلها مباشرة في المسارات الصحيحة داخل مجلد تثبيت اللعبة على جهازك لتجربتها مباشرة.

> [!NOTE]
> المسار الافتراضي لمجلد بيانات اللعبة (Factorio Data Path) على جهازك هو:
> `C:\Program Files (x86)\Steam\steamapps\common\Factorio\data`
> 
> يمكنك استخدام ملف [file_mappings.json](file:///c:/dev/Factorio%20arabic_translation.po/file_mappings.json) البرمجي لقراءة هذه المسارات تلقائياً بواسطة السكربت.

---

## 🗺️ خريطة مسارات ملفات الترجمة العربية (`ar`)

تحتوي الجداول التالية على مسار كل ملف في مشروع الترجمة الحالي، والمسار المقابل له في مجلد اللعبة الأصلي:

### 1. الملفات الأساسية وإضافات اللعبة (Core & Expansions)

تقع هذه الملفات مباشرة في المجلد الرئيسي للترجمة `ar/` ويتم حقنها في مجلدات الـ Modules المقابلة لها:

| اسم الملف في المشروع | مسار الحقن في مجلد اللعبة (`data/`) | وصف الملف |
| :--- | :--- | :--- |
| [`ar/core.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/core.cfg) | `core/locale/ar/core.cfg` | واجهة المستخدم الأساسية للعبة، القوائم الرئيسية، والإعدادات. |
| [`ar/info.json`](file:///c:/dev/Factorio%20arabic_translation.po/ar/info.json) | `core/locale/ar/info.json` | ملف إعدادات اللغة وتحديد خطوط الخط العربي المدعومة. |
| [`ar/base.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/base.cfg) | `base/locale/ar/base.cfg` | أسماء الأدوات والآلات والوصفات الأساسية للعبة. |
| [`ar/space-age.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/space-age.cfg) | `space-age/locale/ar/space-age.cfg` | نصوص كواكب الفضاء الجديدة، الكيانات والآلات في توسعة الفضاء. |
| [`ar/elevated-rails.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/elevated-rails.cfg) | `elevated-rails/locale/ar/elevated-rails.cfg` | نصوص السكك الحديدية المرتفعة والجسور. |
| [`ar/quality.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/quality.cfg) | `quality/locale/ar/quality.cfg` | نصوص نظام جودة الأدوات والمواد الجديد. |

---

### 2. سيناريوهات وأطوار اللعب (Scenarios)

تقع هذه الملفات في المجلد `ar/scenarios/` ويتم حقنها داخل المود الأساسي `base` تحت مجلد `scenarios`:

| اسم الملف في المشروع | مسار الحقن في مجلد اللعبة (`data/`) | وصف الطور / السيناريو |
| :--- | :--- | :--- |
| [`ar/scenarios/freeplay.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/scenarios/freeplay.cfg) | `base/scenarios/freeplay/locale/ar/freeplay.cfg` | طور اللعب الحر الأساسي (أهم طور باللعبة). |
| [`ar/scenarios/sandbox.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/scenarios/sandbox.cfg) | `base/scenarios/sandbox/locale/ar/sandbox.cfg` | طور البناء الحر (Sandbox). |
| [`ar/scenarios/pvp.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/scenarios/pvp.cfg) | `base/scenarios/pvp/locale/ar/pvp.cfg` | طور لاعب ضد لاعب (Multiplayer PvP). |
| [`ar/scenarios/wave-defense.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/scenarios/wave-defense.cfg) | `base/scenarios/wave-defense/locale/ar/wave-defense.cfg` | طور الدفاع ضد موجات الوحوش. |
| [`ar/scenarios/rocket-rush.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/scenarios/rocket-rush.cfg) | `base/scenarios/rocket-rush/locale/ar/rocket-rush.cfg` | طور تحدي اندفاع الصواريخ. |
| [`ar/scenarios/supply.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/scenarios/supply.cfg) | `base/scenarios/supply/locale/ar/supply.cfg` | طور تحدي الإمدادات المتواصلة. |
| [`ar/scenarios/team-production.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/scenarios/team-production.cfg) | `base/scenarios/team-production/locale/ar/team-production.cfg` | طور الإنتاج التعاوني بين الفرق. |

---

### 3. شروحات ودروس تفاعلية (Tutorials)

تقع هذه الملفات في المجلد `ar/tutorials/` ويتم حقنها داخل المود الأساسي `base` تحت مجلد `tutorials`:

| اسم الملف في المشروع | مسار الحقن في مجلد اللعبة (`data/`) | وصف الدرس |
| :--- | :--- | :--- |
| [`ar/tutorials/trains-basic-signals.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/tutorials/trains-basic-signals.cfg) | `base/tutorials/trains-basic-signals/locale/ar/trains-basic-signals.cfg` | دروس إشارات السكك الحديدية الأساسية. |
| [`ar/tutorials/trains-advanced-signals.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/tutorials/trains-advanced-signals.cfg) | `base/tutorials/trains-advanced-signals/locale/ar/trains-advanced-signals.cfg` | دروس الإشارات المتسلسلة المتقدمة (Chain Signals). |
| [`ar/tutorials/trains-stations.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/tutorials/trains-stations.cfg) | `base/tutorials/trains-stations/locale/ar/trains-stations.cfg` | محطات القطارات وجداول الرحلات. |
| [`ar/tutorials/entity-transfers.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/tutorials/entity-transfers.cfg) | `base/tutorials/entity-transfers/locale/ar/entity-transfers.cfg` | آليات التفاعل اليدوي ونقل الموارد بين الآلات. |
| [`ar/tutorials/stack-transfers.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/tutorials/stack-transfers.cfg) | `base/tutorials/stack-transfers/locale/ar/stack-transfers.cfg` | آليات النقل السريع للحزم والمجموعات. |

---

### 4. مراحل الحملة والتدريب الأساسي (Campaigns)

تقع هذه الملفات في المجلد `ar/campaigns/` ويتم حقنها داخل المود الأساسي `base` تحت مجلد `campaigns`:

| اسم الملف في المشروع | مسار الحقن في مجلد اللعبة (`data/`) | وصف المرحلة |
| :--- | :--- | :--- |
| [`ar/campaigns/tight-spot.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/tight-spot.cfg) | `base/campaigns/tight-spot/locale/ar/tight-spot.cfg` | طور قصة "البقعة الضيقة" (Tight Spot). |
| [`ar/campaigns/transport-belt-madness.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/transport-belt-madness.cfg) | `base/campaigns/transport-belt-madness/locale/ar/transport-belt-madness.cfg` | طور "جنون سيور النقل" (الملف التعريفي العام). |
| [`ar/campaigns/transport-belt-madness_level-01.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/transport-belt-madness_level-01.cfg) | `base/campaigns/transport-belt-madness/level-01/locale/ar/transport-belt-madness_level-01.cfg` | طور "جنون سيور النقل" - المستوى الأول. |
| [`ar/campaigns/transport-belt-madness_level-02.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/transport-belt-madness_level-02.cfg) | `base/campaigns/transport-belt-madness/level-02/locale/ar/transport-belt-madness_level-02.cfg` | طور "جنون سيور النقل" - المستوى الثاني. |
| [`ar/campaigns/transport-belt-madness_level-03.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/transport-belt-madness_level-03.cfg) | `base/campaigns/transport-belt-madness/level-03/locale/ar/transport-belt-madness_level-03.cfg` | طور "جنون سيور النقل" - المستوى الثالث. |
| [`ar/campaigns/tutorial.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/tutorial.cfg) | `base/campaigns/tutorial/locale/ar/tutorial.cfg` | الحملة التدريبية الأساسية للعبة (العامة). |
| [`ar/campaigns/demo_level-01.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/demo_level-01.cfg) | `base/campaigns/tutorial/level-01/locale/ar/demo_level-01.cfg` | مرحلة التدريب الأولى (التحطم والبداية). |
| [`ar/campaigns/demo_level-02.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/demo_level-02.cfg) | `base/campaigns/tutorial/level-02/locale/ar/demo_level-02.cfg` | مرحلة التدريب الثانية (إنشاء البنية التحتية الأساسية). |
| [`ar/campaigns/demo_level-03.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/demo_level-03.cfg) | `base/campaigns/tutorial/level-03/locale/ar/demo_level-03.cfg` | مرحلة التدريب الثالثة (توليد الطاقة البخارية وأجهزة الرادار). |
| [`ar/campaigns/demo_level-04.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/demo_level-04.cfg) | `base/campaigns/tutorial/level-04/locale/ar/demo_level-04.cfg` | مرحلة التدريب الرابعة (البحوث المتقدمة والدفاعات المؤتمتة). |
| [`ar/campaigns/demo_level-05.cfg`](file:///c:/dev/Factorio%20arabic_translation.po/ar/campaigns/demo_level-05.cfg) | `base/campaigns/tutorial/level-05/locale/ar/demo_level-05.cfg` | مرحلة التدريب الخامسة (إعادة بناء القاعدة القديمة والانطلاق). |

---

## 🛠️ كيف سيعمل سكربت الحقن التلقائي في المستقبل؟

السكربت الذي سنقوم ببنائه لاحقاً (بلغة **PowerShell** أو **Python**) سيعمل باتباع الخطوات التالية:

1. **قراءة ملف التوثيق البرمجي (`file_mappings.json`):** سيقوم السكربت بقراءة مسار تثبيت اللعبة والخرائط بالكامل.
2. **التحقق من وجود المجلدات في اللعبة:** سيتأكد من وجود مجلدات `locale/ar/` المقابلة في اللعبة، وإذا لم تكن موجودة سيقوم بإنشائها تلقائياً.
3. **نسخ وحقن الملفات:** سيقوم السكربت بنسخ كل ملف من مشروعك (مثل `ar/campaigns/tight-spot.cfg`) ونقله مباشرة إلى مكانه المخصص في اللعبة (مثل `base/campaigns/tight-spot/locale/ar/tight-spot.cfg`).
4. **دعم التراجع (Rollback):** سيوفر السكربت إمكانية أخذ نسخة احتياطية (Backup) من ملفات اللعبة الأصلية قبل التعديل لضمان عدم تأثر سلامة اللعبة بأي شكل.
