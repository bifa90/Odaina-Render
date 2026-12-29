# خطة Odaina Render — Agent Execution Plan Final v1.2

**الحالة:** نهائية للتأسيس والتنفيذ المرحلي، مبنية على `odaina_render_agent_execution_plan_v2.md` المرفق.  
**تاريخ الإصدار:** 2026-12-28  
**الفرع:** الفرع الحالي المخصص للجلسة؛ لا يبدّله الوكيل ولا ينشئ فرعًا آخر في Arena.  
**قاعدة التنفيذ:** لا تبدأ مهام المنتج قبل اجتياز G0؛ ولا تنتقل إلى مرحلة قبل اجتياز بوابتها.

> **المصدر:** «الموجه» هو هذه الخطة نفسها. اعتمدت هذه النسخة النهائية على v2 المرفقة وحسمت تعارضاتها الداخلية بقرارات `ADR-F` أدناه. أي تعديل لاحق للنطاق أو القبول يُعالج بADR ضمن PR تراكمي للمرحلة، لا بتعديل صامت.

---

## 0. سلطة الوثيقة وعقد عمل الوكيل

### 0.1 الأولوية

1. تعليمات النظام والمستخدم والفرع الحالي المخصص للجلسة.
2. قرارات ADR المعتمدة والمؤرخة، بشرط ألا تضعف بوابة قبول دون موافقة صريحة.
3. هذه الخطة النهائية.
4. الوثائق التفسيرية والملاحق.

أي تعارض بين وثيقتين يُوقف المهمة ويُرفع في Issue/PR مع اقتراح ADR؛ لا يُحل bằng اختيار الوكيل منفردًا.

### 0.2 مسؤوليات الوكيل

- تحويل كل مهمة إلى Issue، ثم تنفيذ أصغر شريحة كاملة: كود + اختبار/قياس + وثيقة عند الحاجة + دليل.
- استخدام الفرع الحالي في Arena وعدم إنشاء/تبديل/دفع فروع أخرى. خارج Arena يمكن استخدام `agent/issue-<n>-<slug>` إذا لم يحدد النظام فرعًا آخر.
- تنفيذ عقد `ADR-W-01`: تجميع الخطوات الفرعية المرتبطة، ثم التحقق من الأخطاء والأدلة بعد كل مجموعة، مع commit وpush **بدون دمج** وPR تراكمي واحد لكل مرحلة على الفرع الحالي.
- تحديث PR المرحلة بعد كل push وتشغيل CI؛ لا فتح PR منفصل لكل commit ولا دمج بعد كل مهمة أو push.
- دمج PR المرحلة **فقط في نهاية المرحلة** عند اجتياز بوابتها وعدم وجود Blocker أو تحقق جوهري مؤجل.
- تشغيل الفحوص المتاحة وتوثيق أي `verification-deferred` بسبب + خطوة التحقق + مالكها.
- تحديث حالة المهمة والبوابة بأدلة، لا بانطباعات.

### 0.3 قيود ملزمة

- لا بناء مباشر على `main` ولا إعادة كتابة تاريخ منشور.
- لا تبعية أو أصل بلا مصدر وجرد ترخيص.
- لا أسرار أو مسارات خاصة أو بيانات عملاء في المستودع/الأدلة.
- لا ادعاء اختبار أو أداء Windows/GPU لم يُنفّذ فعليًا.
- لا وعود بتحليل daylight معاير Lux/DF، أو حصر تنفيذي، أو مخططات كهرباء/سباكة تنفيذية من مخرجات بصرية.
- لا إخفاء فقد الاستيراد/الطهي أو الاستبدال؛ كل فقد أو تحذير ظاهر للمستخدم.
- لا تُنفّذ ميزة بلا معرف قبول وبوابة ودليل.
- لا دمج PR المرحلة مع Blocker مفتوح أو تحقق جوهري مؤجل، حتى لو كان CI أخضر.

### 0.4 تعريف الحالات

- **Ready — Phase 0:** الخطة النهائية وIssue والقوالب والفرع الحالي متوافرة، والمهمة الأولى محددة.
- **Ready — product phase:** بوابة السابق اجتازتها، والمدخلات والأصول والتراخيص وملفات القبول موجودة، وخطوات التحقق قابلة للتنفيذ.
- **Done-Verified:** كل معايير القبول اجتازتها بدليل، CI أخضر على المنصتين للكود المشترك، لا فقد صامت، ولا تحقق جوهري مؤجل.
- **Limited Release:** إصدار مقيّد بموافقة مستخدم وADR يحدد القيود؛ لا يُعد `Done-Verified` ولا يمرر بوابة لم تُختبر.

---

## 1. سجل القرارات النهائية

| ADR | القرار النهائي | أثر تنفيذي |
|---|---|---|
| ADR-F-01 | الجمهور: معماري + مصمم داخلي ضمن Archviz بصري وتسليمي؛ ليس CAD/BIM تنفيذيًا. | شخصيتان، Corpus وقوالب وبوابات قبول داخلية. |
| ADR-F-02 | Output Pack وحدة إنتاج P0، مع حزمة `Architect` وحزمة `Interior`. | التسليم حزمة كاملة لا صورة مفردة فقط. |
| ADR-F-03 | سجل المعايير في §2 هو المرجع الوحيد للمعاني والحالات؛ R-15 للرياح وR-17 للستائر؛ R-17/R-18 مشروطان. | لا تُستخدم رموز legacy بغير تعريف؛ أي رمز غير معرّف reserved. |
| ADR-F-04 | المخرجات «بصرية/تنسيقية»؛ لا ادعاء معايرة رقمية أو توثيق تنفيذي. | labels وPreflight وحظر ادعاءات Lux/DF والقياسات التنفيذية. |
| ADR-F-05 | Profiles معرّفة بـ OUT-03…06 وOUT-08؛ فيديو v1 مسودة فقط. | لا لبس بين ملفات الإخراج ومعرّفات Profiles؛ A3/A2 ضمن OUT-06 وفيديو 1080p30 ضمن OUT-08. |
| ADR-F-06 | G0 تشترط إغلاق ADR-F-01…13 وADR-W-01؛ التعليق لا يمرر البوابة. | لا مهام منتج قبل إغلاق القرارات وعقد العمل التراكمي. |
| ADR-F-07 | الهوية ثابتة عبر `ElementId` + مفتاح مصدر؛ عند غياب GUID يُستخدم fallback deterministic موثق. | معالجة SKP/FBX/OBJ دون ادعاء GUID وهمي أو collisions صامتة. |
| ADR-F-08 | v1 تشمل SKP/IFC/glTF/FBX/OBJ؛ العملية الخارجية مسموحة بعد ترخيص. | Spike ومستورد واختبارات لكل صيغة، وG1 تشملها جميعًا. |
| ADR-F-09 | أنواع Views: `persp, ortho, section, plan, elevation, rcp`. | تنفيذ واختبار كل نوع قبل G2؛ لا حذف plan/elevation/rcp. |
| ADR-F-10 | عشر لغات: ar/en مراجعة بشرية، والثماني الأخرى آلية موسومة؛ قائمة اللغات معتمدة في §2. | i18n بنية مبكرة في م1/م2 واكتمال م6. |
| ADR-F-11 | Manifest canonical deterministic؛ استئناف نفس Build/المدخلات/الإعدادات ينتج Manifest مطابقًا. | تطابق الصور بين الأجهزة له tolerance مستقل وموثق، ولا يغيّر معيار Manifest. |
| ADR-F-12 | لا Output Pack مصغّر في م2؛ أول تنفيذ له بعد G4 في م5. | إزالة الاستثناء الذي كان يكسر ترتيب البوابات. |
| ADR-F-13 | ميزانيات C-11/F-2 تُعتمد بأرقام وأجهزة في ADR قبل G0. | لا أرقام وهمية ولا بوابة «ضمن الميزانية» دون قيم مسماة. |
| ADR-W-01 | عقد العمل التراكمي: مجموعات خطوات فرعية ثم تحقق، commit/push دون دمج، PR واحد لكل مرحلة، والدمج في نهاية المرحلة فقط. | تفاصيل القرار في `docs/adr/ADR-W-01-cumulative-phase-workflow.md`؛ لا دمج مع Blocker. |

### 1A. بروتوكول A/B ثم Hybrid

1. سجّل المرشحات مسبقًا: مرشحان كلما أمكن، أو مرشح + بديل أمان بسيط، خلف adapter واحد.
2. عند التقارب، ابنِ مسارين مصغّرين متكافئين وظيفيًا على Corpus واحد وإعدادات وأجهزة مرجعية مسماة.
3. اكتب المعايير والأوزان قبل القياس ولا تغيّرها بعده. البوابات المانعة: لا فقد صامت، حتمية Cook، ترخيص متوافق، ميزانيات معتمدة، ومنصتان قبل اعتماد الإنتاج.
4. إذا فاز مرشح بهامش مسبق مثل `≥10%` في النقاط المرجحة دون كسر بوابة مانعة، اعتمده واحتفظ بالآخر كبديل موثق.
5. عند التعادل، ادرس هجينًا واحدًا على الأقل: runtime selector أو مرحلي أو جودة، مع fallback واختبارات وكلفة وتاريخ إعادة نظر.
6. الهوية الثابتة وحتمية Cook وعدم الفقد الصامت وميزانيات الجهاز وصفر Readback في حلقة الإطار وعزل التراخيص غير قابلة للمساومة.
7. الدليل: مصفوفة Corpus × جهاز × مرشح + ADR بالنتيجة والبديل وشرط إعادة الفتح + خطة تراجع.
8. تأجيل Windows/GPU الحقيقي مسموح في Spike مع `verification-deferred` فقط؛ لا يمرر G0/G4/Done-Verified.

### 1B. المهام الطويلة وانتظار صادق

- مركز مهام واحد يعرض الاسم والمرحلة ونسبة موزونة وزمنًا منقضيًا وETA نطاقًا وسرعة وحالة وأزرار cancel/pause/resume/restart وسجلًا.
- النسبة من وحدات حقيقية قابلة للعدّ وأوزان مقاسة؛ إذا كان المقام مجهولًا تظهر المرحلة ومؤشر غير محدد فقط، بلا نسبة وهمية. النسبة رتيبة إلا عند إعادة تخطيط مسجلة.
- ETA من معدل متحرك ومعايرة سابقة، ويُعرض كنطاق مع سجل دقة التقدير.
- لا heavy/sync IO أو GPU Readback في معالج حدث الواجهة؛ شرائح تعاونية هدفها ~8ms وتنبيه عند تجاوز 50ms، مع أولوية UI ثم Preview ثم Cook ثم Export.
- نبض/watchdog، حفظ تلقائي قبل المهام الطويلة، استئناف من Cache/نقاط حفظ، وتنظيف الأقفال والعمليات اليتيمة.
- عند ضغط الموارد تُخفَّض الأولوية أو تُرحّل وتُعلن الجودة المنخفضة بدل إيقاف الواجهة بصمت.
- Acceptance: Corpus ضخم وبطء IO محاكى، تبقى الواجهة قابلة للتنقل والإلغاء، ويستجيب الإلغاء في زمن موثق، ويُنتج Resume Manifest مطابقًا لنفس Build/المدخلات/الإعدادات.

---

## 2. السجل المعياري التنفيذي

### 2.1 Constants المستخدمة

| الرمز | التعريف التنفيذي |
|---|---|
| C-01 | الجمهور والنطاق: معماري + مصمم داخلي، Archviz بصري. |
| C-05 | حفظ المصدر وعدم الكتابة فوقه، مع بصمات المدخلات. |
| C-06 | الهوية وعدم الفقد الصامت عبر Import/Cook/Output. |
| C-07 | حتمية الطهي والcache بالبصمة. |
| C-11 | ميزانيات الأداء: p95/أسوأ إطار/ذاكرة/VRAM على أجهزة مسماة، وقيمها في ADR-F-13. |
| C-16 | جرد التبعيات والأصول والتراخيص. |
| C-17 | i18n/RTL وحالة كل لغة. |

الرموز `C-02…C-18` غير المذكورة هنا ليست بوابات v1؛ أي استخدام لاحق لها يحتاج تعريفًا وADR.

### 2.2 Performance / rendering F registry

| الرمز | المعنى والحالة |
|---|---|
| F-1 | Occlusion conservative مع تأكيد ثانٍ؛ ملزم. |
| F-2 | ميزانيات p95/أسوأ إطار وذاكرة على جهاز مسمى؛ ملزم بعد ADR-F-13. |
| F-3 | Overdraw + Depth Prepass مشروط + فصل Alpha-Tested؛ ملزم بقياس. |
| F-4 | خطوات تحسين الشبكة؛ ملزم. |
| F-5 | LOD بخطأ شاشة وHysteresis وتنقيط/قطع وProxy؛ ملزم. |
| F-6 | حوض خامات وسياسة قنوات؛ ملزم. |
| F-7 | CSM ظلال شمس؛ ملزم. |
| F-8 | انضباط wgpu/Pipelines/Permutations/Bundles؛ ملزم. |
| F-9 | reserved في هذه النسخة؛ لا يُستخدم دون تعريف وADR. |

### 2.3 Realism R registry

| الرمز | المعنى | الحالة في v1 |
|---|---|---|
| R-1 | عيوب الخشونة | core |
| R-2 | أقنعة AO/Curvature/Position/Normal/Up/BaseGradient | core |
| R-3 | ORM | core |
| R-4 | تآكل الحواف | core |
| R-5 | Decals بحدود measured | core مع حدود |
| R-6 | Triplanar عند UV فاسد | core مع حدود |
| R-7 | POM مشروط | conditional |
| R-8 | توسيع خشونة Mips | core |
| R-9 | بلل/برك بالمسامية | core مع حدود |
| R-10 | ظلال اتصال | core |
| R-11 | مجسات انعكاس ساكنة | core |
| R-12 | سطح عاكس بطولي | production optional |
| R-13 | رقع شمس/كوستيكس/غبار موسومة | production optional |
| R-14 | نباتات بطاقية | core |
| R-15 | رياح رؤوس مع cutoff | core |
| R-16 | reserved | غير مستخدم |
| R-17 | ستائر | conditional فقط بعد Spike/ADR |
| R-18 | قواعد entourage للمقاس/الضوء/الظل | conditional فقط بعد Spike/ADR |
| R-19 | ماء بسيط | production optional |
| R-20 | قوالب كاميرات | core |
| R-21 | عدسة/DOF متحفظ | production optional |

### 2.4 Output registry

| الرمز | المخرج |
|---|---|
| OUT-01 | Manifest canonical مع بصمات وتحذيرات. |
| OUT-02 | naming pattern وآمن ASCII اختياري دون تغيير الاسم الداخلي. |
| OUT-03 | web profile: 1920×1080. |
| OUT-04 | display profile: 2560×1440. |
| OUT-05 | hero profile: 3840×2160. |
| OUT-06 | print profiles: A3/A2 عند 300dpi مع orientation مذكور. |
| OUT-07 | Preflight: ready/warning/blocking. |
| OUT-08 | video draft: 1920×1080، 30fps؛ ليس فيديو إنتاجي نهائي. |
| OUT-09 | visual diagrams + PDF boards بالعربية RTL. |
| OUT-10 | finishes وFF&E schedules مع مصدر الكمية وتحذير تقديرية. |
| OUT-11 | AOV/alpha للمخرجات الإنتاجية. |
| OUT-12 | variant matrix + Contact Sheet. |

### 2.5 Languages

القائمة المعتمدة: `ar, en, fr, de, es, it, pt, ru, zh, ja` — عشر لغات.  
`ar/en` مراجعة بشرية؛ `fr/de/es/it/pt/ru/zh/ja` آلية موسومة بالحالة. لا تُعلَن أي لغة «نهائية» قبل فحص مفاتيح/RTL/أرقام.

---

## 3. نطاق v1

### داخل v1

1. **Import/Safety:** SKP/IFC/glTF/FBX/OBJ، تطبيع الوحدات والمحاور، ترميم آمن، هوية ثابتة مع fallback عند غياب GUID، مخزن metadata، وتقرير فقد/تحذيرات بالعربية أولًا.
2. **Cook:** حتمي ومخزّن بالبصمة، ضغط شبكات + zstd addressable chunks، F-4/F-5، أقنعة R-2، ORM R-3، Triplanar R-6، Mips R-8، رياح R-15 فقط، مجسات R-11، Manifest.
3. **Scene/Blocks:** layers/groups/rooms/zones، مكتبة كتل موثقة الأبعاد/الترخيص/LOD، instancing، تحويلات، snapping/proximity، undo/alternatives.
4. **Views:** منظور/ortho/section/plan/elevation/rcp، كاميرات محفوظة وViewSets، قوالب معمارية وغرفية R-20.
5. **Materials/Lighting:** PBR بمقياس متر، عيوب R-1، حواف R-4، Decals R-5، بلل R-9، POM مشروط R-7، زجاج/مرايا UVR، شمس/سماء موسومة، مشاهد داخلية، ظلال اتصال R-10، نباتات R-14/R-15. الستائر R-17 وEntourage R-18 مشروطان.
6. **Performance:** ميزانيات معتمدة C-11/F-2، UVR/F-1، Overdraw/F-3، CSM F-7، حوض خامات F-6، انضباط wgpu F-8.
7. **Delivery:** حزمتا Output Pack، PDF عربي RTL، مخططات visual/coordinative، جداول تشطيب/FF&E، Manifest/Preflight، صور، AOV/alpha، فيديو مسودة، مصفوفة بدائل.
8. **Product:** واجهة بسيطة/متقدمة، عربية RTL + تسع لغات أخرى، Windows/Ubuntu، diagnostics قابلة للتصدير.

### خارج v1

التوثيق التنفيذي DXF/DWG والأبعاد التنفيذية، BCF كاملة، daylight calibrated Lux/DF، GIS واسع، VR/متصفح/بانوراما تفاعلية، Photomontage متخصص، أسعار/موردون أحياء/شراء تلقائي، كهرباء/سباك/مطابخ تنفيذية، محاكاة شعر/قماش/سائل، GI ديناميكي كامل أو runtime ray tracing، سوق/إضافات، وفيديو إنتاجي نهائي. كل مسار لاحق يحتاج Spike وبوابة وADR مستقلين.

> الصورة `images.jpg` إن جرى اعتمادها كمرجع: تُسجل مصدرها/حق استخدامها أولًا، ثم تُضاف إلى Corpus كمرجع بصري مع زاوية/إضاءة/مخرجات متوقعة. لا تُعد وحدها مواصفات قبول.

---

## 4. المعمارية وعقود البيانات

| الوحدة | المسؤولية | حد ممنوع |
|---|---|---|
| `core/domain/ids` | الهوية/الوحدات/المحاور/النسخ والمخططات | UI/GPU أو تبعية غير معتمدة |
| `importers` | محوّلات الصيغ الخمس خلف adapter + loss report | ربط مباشر بالعرض |
| `metadata` | GUID/source key/rooms/zones/quantities/table fields | اشتقاق كميات تنفيذية من mesh دون وسم |
| `cook` | repair/optimization/LOD/material data/chunks/manifest | عمل ثقيل في حلقة الإطار |
| `scene/blocks` | شجرة/rooms/zones/كتال/تحويلات/alternatives | تعديل هندسة المصدر |
| `views/diagrams` | كل أنواع Views والخطط/الواجهات/القطاعات/RCP | ادعاء drawing تنفيذي |
| `materials` | PBR/مقياس/عيوب/Decals/wet/POM بحدود | توليد procedural حي أثناء الرسم |
| `lighting` | sun/sources/interior scenes/IBL/probes | أرقام معايرة غير موثقة |
| `renderer` | wgpu Preview/Production + UVR + CSM/pool | استيراد مكتبة عرض خارجية في باقي الوحدات |
| `post/output` | ACES/Profiles/Output Packs/PDF/schedules/Manifest/Preflight | فرض converter واحد على كل المنصات |
| `ui/commands/i18n` | UI عربية + Commands + resources/RTL | منطق أعمال خارج Commands أو نصوص مدمجة |
| `platform/diagnostics` | capabilities/budgets/tasks/logs/benchmark banks | افتراض GPU قوي أو منصة واحدة |

### عقود يجب تجميدها في م1–م2

- `ElementId ↔ (source file, source GUID/handle or deterministic fallback)`؛ fallback يتضمن normalized source key + element path/index + occurrence + schema version، ويمنع collisions.
- `Block`: `id, dims_m{W,D,H}, origin + coordinate_space, category, material_slots, license, thumbnail, lod_policy, clearance_hint?`.
- `View`: `id,name,kind{persp,ortho,section,plan,elevation,rcp}, camera{pos,target,fov_or_lens,projection,clip?}, visible_layers_zones, lighting_scene, default_profile`.
- `LightingScene`: sun `{date,time,location,north}` أو fixtures `{fixture_id,type,cct,intensity,unit,dim,zone}`؛ وحدات الإحداثيات والاتجاه موضحة.
- `OutputPack`: `pack_id, views[], variant_matrix, profiles[], naming_pattern, board_template, include_schedules, include_manifest`.
- `Profile`: `profile_id,width,height,dpi?,fps?,orientation,format,color_profile`.
- `Manifest`: canonical JSON ببصمات المشروع/Cook/الإعدادات/الملفات/التحذيرات/Build Version؛ لا timestamp غير محدد في حقل الحتمية.

---

## 5. Cook والرندر

### 5.1 خط Cook

1. سجل المدخلات ببصمات؛ لا تكتب فوق المصدر.
2. طبّع الوحدات←متر والمحاور←قاعدة موثقة، وأبلغ عن الأسماء/المواد المفقودة أو المكررة.
3. رمّم Normals/UV/weld بأمان مع تحذيرات ظاهرة.
4. نفّذ F-4: فهرسة ← vertex cache ← vertex fetch ← تكميم؛ قِس ACMR والحجم وزمن الفك. يُقاس Overdraw في الرندر لا هنا.
5. ولّد LOD بـ F-5: خطأ ~0.5–1px افتراضي قابل للضبط، Hysteresis، دither/cut، Proxy/Impostor، وسوم حماية.
6. اشتق R-2 للمساكن المناسبة وعلّم غير المدعوم.
7. جهّز F-6/R-3/R-1/R-6/R-8 بمقياس حقيقي وبذور غير متكررة.
8. أضف رياح R-15 ومجسات R-11 وتحذير تسرب، وظلال اتصال R-10 كبيانات عرض.
9. احزم GLB مضغوط + zstd chunks + Manifest.
10. أثبت إعادة طهي حتمية لنفس Build/المدخلات/الإعدادات، وحذف الحزمة لا يفقد عمل المستخدم.

**بوابة Cook:** لا فقد صامت في Corpus، تقرير عربي مقروء، زمن/حجم/أخطاء LOD على أجهزة مرجعية.

### 5.2 UVR — الرؤية الموحدة (تعادل legacy §4.11)

1. hierarchical spatial index.
2. اتحاد أحجام رؤية: primary ∪ reflection ∪ shadow.
3. occlusion محافظ: PVS/rooms للداخلي، Hi-Z بالإطار السابق + تأكيد ثانٍ للعام؛ لا يُستبعد مرئي محتمل بممر واحد غير مؤكد.
4. مرايا مستوية: reflected camera + Oblique Near Plane + Scissor/mask + self-exclusion، تكرار واحد افتراضيًا.
5. الزجاج في ممر منفصل بعد المعتم؛ Depth Prepass ممنوع على الشفاف.

### 5.3 القياس والواقعية

- كل تقرير: p50/p95/p99/ worst frame/stalls + draw calls/triangles/material memory؛ البوابات على p95 والأسوأ.
- CSM وVSM: CSM في v1؛ VSM لاحق مشروط.
- لا temporal upscaling قبل Spike يثبت Motion Vectors/Jitter/transparency masks؛ البديل adaptive internal resolution.
- تُطبَّق الواقعية وفق سجل R في §2.3؛ الرموز `production optional` لا تُدرج في بوابة Base Pack إلا إذا فُعّلت بـADR.

---

## 6. Backlog والبوابات

> تنفيذ بالترتيب وفق `ADR-W-01`: كل Issue لها قبول measurable وحدود tolerance وجهاز مسمى عند Performance، مع مجموعات خطوات فرعية وتحقق من الأخطاء بعد كل مجموعة، وcommit/push دون دمج وCI بعد كل push، وPR تراكمي واحد للمرحلة. لا دمج قبل نهاية المرحلة أو مع Blocker.

### المرحلة 0 — التأسيس وإثبات الافتراضات

| ID | المهمة | القبول |
|---|---|---|
| AGT-0.01 | repo/هيكل مرجعي + CI فارغ Win/Ubuntu + قوالب Issue/PR/ADR | repo وCI أخضر فارغ |
| AGT-0.02 | اعتماد ADR-F-01…13 وتجميد schemas أولية | ADR موقعة ومؤرخة؛ لا تعليق بديل |
| AGT-0.03 | جرد تبعيات/تراخيص/أصول وقرار عزل GPL/AGPL/FFmpeg | `docs/licenses/inventory`؛ أي تعارض Blocker |
| AGT-0.04 | Corpus 20–50 معماري/داخلي + expectations + حزم مرجعية | Manifest عينات؛ المفتوحة في repo والخاصة ببصمات فقط |
| AGT-0.05 | Spike مستوردات SKP/IFC/glTF/FBX/OBJ وفق §1A | تقرير loss/time/safety لكل صيغة ومسار |
| AGT-0.06 | Spike cook/compression/LOD F-4/F-5 | حجم/خطأ بصري/زمن فك على جهاز مدمج مسمى |
| AGT-0.07 | Spike wgpu + واجهة عربية RTL/تشكيل/أرقام | نموذج + لقطات + معيار نجاح/فشل مسبق |
| AGT-0.08 | أجهزة مرجعية + Benchmark + اعتماد ميزانيات C-11/F-2 | baseline وADR-F-13 بأرقام وأسماء أجهزة |
| AGT-0.09 | تجميد OUT schemas/Profiles/Manifest/Preflight/قوالب | schemas + أمثلة packs + مراجعة الشخصين |
| AGT-0.10 | قوالب الشخصين ViewSets/Templates + معايير UX الأولية | ملفات قابلة للاختبار وحدود وقت التدريب معتمدة |

**G0:** CI أخضر؛ ADR-F-01…13 وADR-W-01 معتمدة؛ Corpus report؛ baseline وميزانيات معتمدة؛ لا Blocker مفتوح. اجتياز G0 هو شرط دمج PR تراكمي لمرحلة 0 **في نهاية المرحلة**، وليس شرطًا للدفع. أي تحقق جوهري مؤجل يعني أن G0 لم تُجتز لمهام المنتج؛ يمكن استمرار Spike فقط.

### المرحلة 1 — النواة والاستيراد والطهي

| ID | المهمة | القبول |
|---|---|---|
| AGT-1.01 | IDs/units/axes/migrations + fallback identity | اختبارات go/return-way بلا collisions |
| AGT-1.02 | مشروع/حزمة/Manifest schemas | حذف وإعادة توليد بلا فقد عمل |
| AGT-1.03 | importer interface + glTF كامل | Corpus glTF بلا فقد صامت |
| AGT-1.04 | SKP importer حسب الترخيص | loss report لكل عينة |
| AGT-1.05 | IFC geometry + metadata + GUID table | quantities من المصدر لا mesh مبسط |
| AGT-1.06 | metadata store rooms/zones/classification | استعلامات اختبارية ناجحة |
| AGT-1.07 | background tasks/cook + task center + i18n resources | لا freeze؛ cancel/resume؛ deterministic re-cook؛ تقرير عربي |
| AGT-1.08 | F-4/F-5 steps 4–5 | LOD errors مسجلة ومقاسة |
| AGT-1.09 | R-2/R-3/R-6/R-8/R-1 + wind R-15 + probes | عينات بلا flicker/شذوذ لمعان غير موثق |
| AGT-1.10 | zstd chunks + `cook-cli` + CI open samples | GUI-less reproduction من clean checkout |
| AGT-1.11 | FBX/OBJ importers + identity fallback + Corpus tests | loss report لكل عينة وكل صيغة |

**G1:** جميع الصيغ الخمس وCorpus.import/cook؛ لا فقد صامت؛ حتمية وسلامة مثبتتان؛ i18n smoke ناجح؛ تقرير زمن/حجم مرجعي.

### المرحلة 2 — المشهد والكاميرات والكتل

| ID | المهمة | القبول |
|---|---|---|
| AGT-2.01 | wgpu Preview خلف internal interface | نافذة رسم على المنصتين في CI/جهاز |
| AGT-2.02 | orbit/walk/top + Picking + transforms + Undo/Redo | مهام معمارية دون مطوّر |
| AGT-2.03 | scene tree layers/groups/rooms/zones + visibility states | حفظ/استعادة الحالات |
| AGT-2.04 | View/ViewSet لجميع الأنواع الستة | اختبار لكل kind + scale/north حيث ينطبق |
| AGT-2.05 | قوالب كاميرات R-20 | لقطات قياسية بنقرة |
| AGT-2.06 | block library v1 + scale/license/LOD checks | لا كتلة صامتة المقاس |
| AGT-2.07 | snapping/alignment/distribution/array + overlap warning | غرفة مرجعية دون تكرار قياس يدوي |
| AGT-2.08 | direct edit + affected re-cook + immediate preview | أثر فوري وجودة تكتمل خلفيًا مع وسم Preview |
| AGT-2.09 | i18n UI resources + RTL screenshots | لا نصوص مدمجة؛ مفاتيح/RTL ناجحة |

**G2:** معماري ومصمم داخلي خارجيان ينفذان مشهد/غرفة + ViewSet على جهاز مسمى ضمن ميزانيات ADR-F-13.

### المرحلة 3 — الخامات والإضاءة والأنظمة الداخلية

| ID | المهمة | القبول |
|---|---|---|
| AGT-3.01 | PBR editor متدرج + قوالب بمقياس متر | خامة تُبنى/تُطبق/تُقارن |
| AGT-3.02 | R-1/R-2/R-4 + roughness derivation | بذور غير متكررة ولا سطح مسطح بلا مبرر |
| AGT-3.03 | R-5/R-9 + POM مشروط R-7 | measured cost وحدود موثقة |
| AGT-3.04 | glass/mirrors UVR | لا اختفاء/appearance خاطئ في أي pass |
| AGT-3.05 | sun/sky tagged | كل مخرج موسوم ولا يدعي Lux |
| AGT-3.06 | interior lighting scenes + fixture metadata + RCP preview | day/evening/tasks من نفس الكاميرات |
| AGT-3.07 | probes/light bake + R-10/R-11 | داخلي/خارجي ضمن الميزانية المعتمدة |
| AGT-3.08 | نباتات R-14/R-15؛ الستائر R-17 وEntourage R-18 اختياريان بعد Spike | لا عناصر عائمة أو شجر بلا ظل؛ للميزات المشروطة بوابة مستقلة |

**G3:** مشاهد معمارية/داخلية وفق قائمة VIS-01: مقياس صحيح، لا عناصر عائمة، ظلال موجودة، عيوب مرايا/زجاج موثقة، وتكلفة ضمن ADR-F-13؛ توقيع الشخصين الخارجيين.

### المرحلة 4 — الأداء والرؤية الموحدة

| ID | المهمة | القبول |
|---|---|---|
| AGT-4.01 | frame instrumentation p50/p95/p99/worst/stalls | تقارير على p95 لا المتوسط |
| AGT-4.02 | spatial index + UVR + mirror/shadow/glass tests | مشهد UVR ناجح |
| AGT-4.03 | conservative occlusion F-1 + confirmation pass | لا مرئي مختفي + before/after |
| AGT-4.04 | Overdraw + conditional depth prepass + alpha split F-3 | Overdraw report لكل reference |
| AGT-4.05 | material pool F-6 + pipelines/permutations/bundles F-8 | zero readback في frame loop + measured first-use stalls |
| AGT-4.06 | CSM F-7 + static shadow cache + pass budgets | flicker ضمن tolerance معتمد |
| AGT-4.07 | resource governor/scheduling §1B | quality drop معلن + UI response measured تحت حمل |
| AGT-4.08 | temporal upscaling spike أو إغلاقه لصالح adaptive resolution | ADR بالقياس فقط |

**G4:** أهداف C-11/F-2 على كل جهاز مرجعي في 3 مشاهد على الأقل + UVR/mirrors/occlusion gates؛ لا يُجتاز بverification مؤجل.

### المرحلة 5 — الإنتاج وحزم التسليم

| ID | المهمة | القبول |
|---|---|---|
| AGT-5.01 | Profiles OUT-03…06 + OUT-08 + naming OUT-02 + color profile | اختيار ملف يحدد size/format/color معًا |
| AGT-5.02 | Output Pack engine + export queue/task center | Architect وInterior من إعداد واحد وUI مستجيبة |
| AGT-5.03 | Output Manifest OUT-01 | استئناف same build = Manifest مطابق؛ archive reproduction مع tolerance موثقة للصور |
| AGT-5.04 | Preflight OUT-07 | ready/warning/blocking قبل الإرسال |
| AGT-5.05 | visual diagrams plan/elevation/section/rcp OUT-09 | كل نوع موجود وموسوم «بصري/تنسيقي» |
| AGT-5.06 | PDF boards OUT-09 | board معماري + غرفة بالعربية RTL دون برنامج خارجي للمستخدم |
| AGT-5.07 | schedules OUT-10 | تطابق Scene + ElementId + مصدر الكمية/تقديرية |
| AGT-5.08 | material/mood board OUT-09/10 | تغيير خامة يحدّث اللوحة والجدول |
| AGT-5.09 | صورة إنتاجية كاملة الدقة + AOV/alpha OUT-11 + فيديو مسودة OUT-08؛ DOF R-21 اختياري | مراجعة وفق VIS-01؛ لا ادعاء فيديو نهائي |
| AGT-5.10 | variant matrix OUT-12 | مقارنة عميل دون إعادة ضبط كاميرا |

**G5:** حزمتا Architect وInterior تُنتجان بنقرة من مشاريع Corpus، قابلة للأرشفة وإعادة الإنتاج، ومقبولة من مراجعين خارجيين وفق قائمة قبول معتمدة.

### المرحلة 6 — الواجهة واللغات والإطلاق

| ID | المهمة | القبول |
|---|---|---|
| AGT-6.01 | مسارات قصيرة للشخصين + الوضع المتقدم المطوي + الاختصارات/Undo | مستخدمان يكملان عينة دون مطوّر خلال ≤30 دقيقة وفق دليل البدء السريع |
| AGT-6.02 | i18n شامل للواجهة واللوحات/الجداول/التقارير | ar/en مراجعة بشرية، 8 لغات آلية موسومة، وفحص مفاتيح/RTL ناجح |
| AGT-6.03 | مثبتات Windows/Ubuntu بلا صلاحيات مسؤول افتراضيًا + diagnostics | smoke لفتح/طهي/إخراج على المنصتين |
| AGT-6.04 | دليل بدء سريع + مشروعا خارجي/داخلي بحقوق مفتوحة | مستخدم جديد يصل لحزمة في الجلسة الأولى خلال ≤60 دقيقة |
| AGT-6.05 | جرد تراخيص نهائي + إشعارات + تقرير Benchmark/Corpus | بوابة إطلاق موثقة |

**الإطلاق:** G0…G5 مجتازة والنسخة `Done-Verified`. إذا لم تُحقق الأهداف، فالخيار الوحيد هو `Limited Release` بADR وموافقة مستخدم، وليس إطلاقًا مُتحقَّقًا. حدود 30/60 دقيقة هي قيم افتراضية لهذه النسخة وتُعتمد في AGT-0.10 قبل G2.

---

## 7. قوالب التنفيذ

- Issue template: `.github/ISSUE_TEMPLATE/agent-task.md`.
- PR template: `.github/pull_request_template.md`، مصمم لـPR تراكمي للمرحلة وفق `ADR-W-01`.
- كل Issue يربط `AGT-x.y` بالمعايير والبوابة والمدخلات والمخرجات والأدلة ومخاطر الإيقاف والتراجع والمرحلة/الـ PR التراكمي.
- كل PR يحدد داخل/خارج النطاق والأدلة وCI وبوابة المرحلة وBlockers والمخاطر والترخيص وتغطية اللغات؛ يُدمج فقط في نهاية المرحلة بعد بوابتها، لا بعد كل commit أو push.

---

## 8. الاختبار والأدلة

| الطبقة | الدليل المطلوب |
|---|---|
| unit/integration | CI + tests للـ IDs/migrations/deterministic cook/Commands/Manifest |
| Corpus | import/cook كل عينة + جدول loss/regression + GUID/fallback mapping |
| visual | reference screenshots + VIS-01 + توقيع معماري/مصمم داخلي |
| performance | أجهزة مسماة + p50/p95/p99/worst/stalls/memory + ADR-F-13 |
| long tasks | heavy Corpus + simulated slow IO + monotonic progress/ETA range/cancel/resume/UI response/watchdog |
| platforms | Windows/Ubuntu build + install + smoke |
| languages | keys/RTL/numbers/boards/schedules + human ar/en review |
| delivery | Architect/Interior Pack + archive reproduction + Manifest/Preflight/hashes |

### VIS-01 — قائمة قبول بصرية

- المقياس والأبعاد والعلاقات المكانية صحيحة ضمن tolerance المعلن.
- لا عناصر عائمة أو ظلال ناقصة أو أخطاء واضحة في المرايا/الزجاج.
- كل إضاءة/مخطط موسوم بأنه بصري/تنسيقي ولا يدعي Lux/DF أو قياسًا تنفيذيًا.
- أي عيب متبقٍ موثق بصورة وملاحظة؛ المراجعان الخارجيان يوقعان على القائمة لا على انطباع عام.

**قاعدة البيئة:** أي Windows/GPU حقيقي غير مختبر يُوسم `verification-deferred` مع المالك وخطوة التحقق. لا يُستخدم ذلك لادعاء G0/G4/Done-Verified؛ ولا يُقدَّم عداد cloud بلا GPU حقيقي كقياس مستخدم.

### Waiting/task acceptance

- progress من وحدات حقيقية؛ إذا كان Denominator مجهولًا تظهر phase + indeterminate indicator فقط.
- ETA كنطاق مع rolling rate؛ لا نسبة وهمية تصعد ثم تقفز.
- cancellation/resume tests، وResume same build ينتج Manifest مطابقًا.
- لا heavy/sync IO/GPU readback في UI event handler؛ cooperative slices هدف ~8ms وتنبيه >50ms.

---

## 9. الترخيص والخصوصية والمخاطر

- SPDX/third-party notices مع كل dependency؛ تعارض الترخيص = Blocker حتى ADR.
- لا أصل موزّع بلا مصدر وحق استخدام؛ Corpus الخاصة محلية والبصمات/النتائج غير الحساسة فقط للـ repo.
- لا أسرار/مسارات خاصة/بيانات عملاء في الأدلة؛ paths العامة normalized أو hashed.
- عند loss SKP/IFC/FBX/OBJ: أوقف الدمج، وثّق العينة، فعّل fallback معتمد، ولا إطلاق بفقد صامت.
- عند تعارض GPL/AGPL/FFmpeg: اعزل كعملية خارجية أو استبدل؛ لا دمج قبل قرار.
- عند أداء ضعيف: قِس p95/Overdraw/pool وفعّل scaling معلنًا؛ لا تخفِ Regression.
- عند واجهة عربية مكسورة: أعد Spike الأداة ولا تكمل م6 على أداة فاشلة.
- عند scope creep: ارفض داخل المهمة وافتح Spike لاحقًا في §10.

---

## 10. ما بعد v1

التوثيق الهندسي الكامل، daylight calibrated، GIS/تضاريس، عارض متصفح/VR/بانوراما، Photomontage، شراء/موردون أحياء، تراث ومسح ضوئي، GI/DDGI/VSM/path tracing، سكربتة/إضافات/سوق، وفيديو إنتاجي نهائي. شرط الفتح: حاجة عميل مثبتة بـ Corpus + قياس على أجهزة مرجعية + ADR يحدد الوعد المسموح به.

---

## 11. دورة التنفيذ وحالة المرحلة

1. اعتماد هذه الخطة وADR-F-01…13 وADR-W-01 في Phase 0.
2. إنشاء Issues للـ AGT-0.01…0.10 وتنفيذها على الفرع الحالي بمجموعات خطوات فرعية، مع تحقق من الأخطاء بعد كل مجموعة وcommit/push دون دمج وCI بعد كل push.
3. الحفاظ على PR تراكمي واحد لكل مرحلة وتحديثه بأدلة كل مهمة وفق `ADR-W-01`.
4. اجتياز G0 قبل أي مهام منتج، ثم دمج PR مرحلة 0 **في نهاية المرحلة** فقط إذا لم يبق Blocker.
5. تنفيذ Phase 1 ثم Phase 2…6 بالترتيب وبواباتها، مع PR تراكمي ودمج في نهاية كل مرحلة.
6. أول Output Pack كامل في Phase 5 بعد G4، لا في Phase 2.

### حالة Phase 0 — 2026-12-28

- `AGT-0.01`: مدمج عبر PR #2.
- `AGT-0.02`: مدمج عبر PR #6؛ ADR-F-01…13 معتمدة وSchemas مجمّدة.
- `AGT-0.03`: جرد التراخيص وقرار FFmpeg مدفوعان في PR #8؛ حُسم `B-01` باعتماد `MIT OR Apache-2.0` وإضافة root `LICENSE`.
- `AGT-0.04`: أُنشئت Issue #9 ومجلد Drive خاص؛ سُجل ملفا SKP شخصيان (`222.skp` و`2222.skp`) وملفا GLB مشتقّان (`222.glb` و`2222.glb`) للتجربة الداخلية، مع تأكيد تسمية الكتلتين وعدم تأكيد إصدار إنشاء SKP. أبلغ المالك بفتح/حفظ الملفين في SketchUp 2024 و2022 دون تغيير مرئي مُبلغ به؛ هذه ملاحظة توافق وليست metadata للإصدار أو إثبات `lossless`. تحققت بصمات SHA-256 والأحجام محليًا وتطابقت قيم MD5 والأحجام مع metadata في Drive. نجح GSketch 0.1.50 في قراءة SKP وتصدير/إعادة قراءة `.gsk` مؤقتة، وتطابق `cutlist` JSON ومحتوى PDF بعد تطبيع اسم الملف المؤقت. اجتاز GLB فحص `gltf-validator` بلا أخطاء/تحذيرات، واقتربت حدود المشهد بعد التطبيع من تصدير SKP إلى STL (أقصى فرق نحو 0.0156 و0.0037 ملم)، لكن عدد المثلثات اختلف (+0.90% و+0.76%) وعدم موثوقية استيراد GSketch للـGLB تمنع إعلان سلامة بصرية. أبلغ المالك بتشوه طفيف على Windows GSketch 0.1.50، واللقطة من SketchUp مقترحة كإثبات داعم وليست بديلًا للفحص الهندسي. الفحص البصري `verification-deferred`؛ المالك **م. بلال فضل — Arch. Bilal Fadhl**، والمسار: الأصل أولًا ولقطات PNG، وGLB/IFC كمدخلات مشتقة موثق التحويل، دون إلزام Blender. التفاصيل في `docs/execution/corpus-private-verification.md` و`docs/execution/corpus-format-intake.md`، والاستخدام العام يتطلب مراجعة حقوق مستقلة.
- **دراسة صيغ Phase 0 (ليست تعديلًا لنطاق ADR-F-08):** قارنت عينتا SKP/GLB الخاصتان DAE وSKP وFBX وGLB وOBJ وBLEND، مع تطبيع الوحدات والمحاور وفحص الأسطح والمواد وقوائم القطع. أظهر raw DAE قربًا من STL الأصلي، بينما ظهر الفقد على مسار استيراد/تصدير/إعادة تدوير DAE داخل GSketch، وأظهر GLB الأصلي فروق اكتمال أسطح؛ لذلك التوصية الأولية قيد مراجعة المالك هي الأصل SKP/RVT أولًا ولقطات التطبيق، وGLB/IFC فقط كمدخلات مشتقة موثقة بعد التحقق، دون توصية بإلزام DAE/FBX/OBJ/BLEND. هذه ليست اعتماد صيغة نهائية. أي تقليص v1 إلى ثلاث صيغ أساسية أو إزالة FBX/OBJ يحتاج تعديل ADR منفصل وموافقة صريحة؛ **ADR-F-08 unchanged**، وAGT-0.04 وG0 غير مكتملين. التفاصيل: `docs/execution/corpus-format-study.md`.
- **دفعة إدخال خاصة جديدة — 2026-12-28:** أبلغ المالك بأن نحو 20 مشروعًا أغلبها SKP قيد الرفع، وأقرّ بملكيته الكاملة للأصول المرفوعة، مع تمييز أعمال شخصية/تدريس طلابي، ومفاهيم عملاء مرفوضة يقول المالك إن للعميل نسخة مختلفة ولا حقوق لها، ومشاريع غير مكتملة. هذه بيانات إقرار من المالك وليست تحققًا قانونيًا مستقلًا أو إذنًا بالنشر العام؛ يجب تأكيد تصنيف واكتمال كل ملف. وصلت تسعة ملفات SKP جديدة في آخر جرد، وسُجلت للتجربة الخاصة مع بصمات SHA-256 والأحجام ومطابقة MD5 وحجم Drive، ونجحت فحوص GSketch الأولية وتصدير PDF مصغّر. كان الرفع جاريًا في ذلك الجرد، ولا تُعتبر هذه الملفات عينات معتمدة أو مراجع مخرجات متوقعة قبل المراجعة البصرية والموافقة على expectations وحقوق الاستخدام. الملف `222 (1).skp` ليس مطابقًا بايتًا لـ`222.skp` وعلاقته به غير مؤكدة. التفاصيل في `docs/execution/corpus-private-verification.md`.
- **دفعة الرفع المكتمل — 2026-12-28:** أبلغ المالك باكتمال الرفع؛ آخر جرد في Drive الخاصة 43 ملفًا، منها 21 SKP و3 RVT و2 GLB و13 صورة مع مستندات الإدخال وأرشيف GSketch. سُجلت 13 ملف نموذج جديدًا (10 SKP و3 RVT) مع بصمات SHA-256 والأحجام ومطابقة MD5، وأضيفت صورة `الغسيل.jpg` إلى اللقطات الخاصة دون افتراض علاقة مشروع. نجح GSketch في قراءة ملفات SKP العشرة الجديدة وتصدير PDF أولية، بينما اقتصر فحص RVT على التوقيع والسلامة؛ لم يُجرَ استيراد Revit أو تصدير IFC. جميع ملفات النماذج الـ26 لها بصمات مختلفة، لكن ذلك لا يثبت أنها مشاريع مختلفة. لا تُعتبر العينات معتمدة قبل المراجعة البصرية وexpectations وحقوق الاستخدام. يمكن لاحقًا استخدام مشاريع مرسومة ذاتيًا أو مفتوحة المصدر، مع تفضيل المشاريع العالمية المشهورة أو المباني التاريخية من تعز لأسماء المشاريع، مع نفس مراجعة المصدر والترخيص والحقوق. التفاصيل في `docs/execution/corpus-private-verification.md`.
- `AGT-0.05…0.10`: pending.
- **G0 لم تُجتز**؛ كود المنتج لم يبدأ.
- المطور: **م. بلال فضل — Arch. Bilal Fadhl** بمساعدة الذكاء الصناعي؛ الشعار سيُضاف لاحقًا بصيغة SVG.

### Ready checklist للخطوة التالية

- [x] الخطة v1.2 وتعليمات الوكيل وقوالب Issue/PR محدثة.
- [x] `ADR-W-01` معتمدة لعقد العمل التراكمي.
- [x] اعتماد `MIT OR Apache-2.0` وإضافة root `LICENSE` لحل `B-01`.
- [ ] أدلة AGT-0.04…0.10 وCI والـ Corpus وميزانيات الأداء.
- [ ] اجتياز G0 ثم دمج PR تراكمي لمرحلة 0 في نهايتها.

**الحالة التنفيذية:** PR #8 هو PR تراكمي مفتوح لمرحلة 0؛ أبلغ المالك باكتمال الرفع، وآخر جرد 43 ملفًا في مجلد Drive الخاصة، منها 26 ملف نموذج (21 SKP و3 RVT و2 GLB) و13 صورة. سُجلت بصمات SHA-256 والأحجام ونتائج GSketch لملفات SKP، مع فحص توقيع فقط لملفات RVT؛ لم يُجرَ استيراد Revit أو تصدير IFC. الملفات ما زالت للتجربة الخاصة وليست عينات معتمدة، وتبقى المراجعة البصرية وتأكيد العلاقات بين النسخ وexpectations وحزم المرجعية وManifests وحقوق الاستخدام خطوات معلقة. يمكن لاحقًا استخدام مشاريع مرسومة ذاتيًا أو مفتوحة المصدر، مع تفضيل المشاريع العالمية المشهورة أو المباني التاريخية من تعز لأسماء المشاريع، مع نفس مراجعة المصدر والترخيص والحقوق. مسار `docs/execution/corpus-format-intake.md` توصية أولية قيد مراجعة المالك، وADR-F-08 unchanged، وG0 غير مجتاز والشعار SVG قادم.
