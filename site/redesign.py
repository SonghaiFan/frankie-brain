"""Render Brain web's sourced editorial companion after the original build."""
import hashlib
import html
import json
import re
import shutil

H = html.escape
REVISION = '91f91bc35c8aab153603cd831db14ff0caab543d'
CODE = f'https://github.com/SonghaiFan/frankie-brain/blob/{REVISION}/'


def apply(repo, out):
    config = json.loads((repo / 'site/project.json').read_text())
    for name in ('landing.css', 'landing.js'):
        shutil.copy(repo / 'site' / name, out / name)
    digest = lambda name: hashlib.sha256((out / name).read_bytes()).hexdigest()[:12]
    for path in (out / 'index.html', out / 'zh/index.html'):
        old = path.read_text()
        zh = path.parent.name == 'zh'
        pre = '../' if zh else './'
        def t(en, cn):
            return cn if zh else en
        def src(label, file, anchor=''):
            return f'<a href="{CODE+file+anchor}">{H(label)}</a>'
        core = 'src/components/games/schulte/schulteCore.ts'
        math = 'src/components/games/MathGame.tsx'
        game = 'src/components/games/SchulteGame.tsx'
        replay = 'src/components/SchulteReplay.tsx'
        history = 'src/components/BrainTrainer.tsx'
        title = t('Behind the grid.', '数字背后。')
        intro = t('Task rules, score interpretation, and the browser code that turns a round into a record.', '任务的规则、分数的含义，以及浏览器如何把一次练习变成一份记录。')
        hero = f'''<section class="opening" id="screens"><div class="opening-copy"><h1>{title}</h1><p>{intro}</p><a class="primary" href="{config['app_url']}">{t('Open Brain', '打开 Brain')}<span aria-hidden="true">↗</span></a></div>
          <figure class="app-visual"><div class="visual-crop"><img src="{pre}media/grid-current.png" alt="{t('Actual Frankie Brain app, showing a three-by-three Schulte round.', '真实 Frankie Brain 应用中的三乘三舒尔特练习。')}" width="1468" height="1247" fetchpriority="high"></div><figcaption>{t('The web app, in a recorded 3×3 round.', '网页应用中的一次 3×3 练习截图。')}</figcaption></figure></section>'''
        rules = f'''<section class="chapter" id="games"><span id="demo" class="anchor"></span><h2>{t('The rule is part<br>of the task.', '规则，<br>也是任务的一部分。')}</h2>
          <div class="prose"><p>{t('The numbers are familiar. Their positions are not. In Brain’s default Schulte task, a shuffled 5×5 layout is searched in ascending order. But the code keeps two things separate: where the symbols are, and which symbol should come next.', '数字是熟悉的，位置却不是。Brain 默认的舒尔特任务，是在打乱的 5×5 方格中按升序寻找。代码把两件事分开保存：符号在哪里，以及下一个应该找谁。')}</p>
          <p>{t('That separation matters when reading a result. Reversing a sequence, changing the grid size or alternating black and red targets changes the task itself. This app’s Gorbov variant pairs the same value in black and red; that is a specific implemented rule, not a claim about every historical version.', '这种区分也影响怎样理解成绩。倒转顺序、改变方格大小，或在黑红目标之间切换，改变的是任务本身。这个实现的 Gorbov 规则按同一数值交替黑、红目标；它是本项目的具体规则，并不代表所有历史版本。')}</p></div>
          <figure class="rule-notation" aria-label="{t('The implementation separates layout from target sequence.', '实现把布局与目标序列分开。')}"><div><code>layout</code><span>{t('Where symbols appear', '符号出现的位置')}</span></div><span class="relation" aria-hidden="true">≠</span><div><code>targetOrder</code><span>{t('What comes next', '下一个寻找目标')}</span></div></figure>
          <p class="citation">{t('In the source:', '源码：')} {src(t('preset and order construction', '预设与顺序构造'),core,'#L15-L43')} · {src(t('shuffle and target sequence', '打乱布局与目标序列'),core,'#L275-L343')}</p>
          <div class="construction" id="math"><h3>{t('Build a relation, then hide a part.', '先构造关系，再隐藏一项。')}</h3><p>{t('Quick Math takes a constructive approach to division. It chooses an integer quotient and a divisor, then multiplies them to get the dividend. Only after the relationship is known does it choose which part becomes the question. Clean division follows from how the problem is made.', 'Quick Math 的除法题从一个已知关系出发：先选整数商与除数，相乘得到被除数，再决定隐藏哪一项。除得尽，并不是碰巧抽到了合适的数字，而是题目的构造方式决定的。')}</p>
          <p class="formula"><span>{t('dividend', '被除数')}</span> = <span>{t('quotient', '商')}</span> × <span>{t('divisor', '除数')}</span></p><p class="citation">{src(t('Question construction in MathGame.tsx', 'MathGame.tsx 中的题目构造'),math,'#L38-L76')}</p></div></section>'''
        score = f'''<section class="chapter score-chapter" id="use"><h2>{t('A score answers<br>a specific question.', '一个分数，<br>回答一个具体问题。')}</h2><div class="prose"><p>{t('A Schulte result records how long the sequence took. A Math result counts correct answers. Even inside one app, these are different measures. The useful question is what changed within the same task and settings, rather than whether one number describes a person.', '舒尔特成绩记录完成序列的用时，心算成绩记录答对的题数。即使在同一个应用中，它们也不是同一种度量。更有意义的问题，是在相同任务与设置下发生了什么变化，而不是让一个数字概括一个人。')}</p></div>
          <dl class="measure-pair"><div><dt>{t('Schulte', '舒尔特')}</dt><dd>{t('Elapsed time', '完成用时')}</dd></div><div><dt>Quick Math</dt><dd>{t('Correct answers', '答对题数')}</dd></div></dl><p class="citation">{src(t('The actual result model', '实际成绩数据模型'),'src/types.ts','#L77-L88')}</p>
          <div class="research-note"><h3>{t('Practice and transfer are different questions.', '练习与迁移，是不同的问题。')}</h3><p>{t('Owen and colleagues’ 2010 online study found gains on trained tasks without evidence of transfer to untrained tests. It was not a study of Frankie Brain. Its useful distinction here is between doing a practiced task better and making a broader claim about cognition.', 'Owen 等人 2010 年的在线研究发现，受训任务的表现有所进步，但没有发现向未训练测试迁移的证据。这不是对 Frankie Brain 的研究。这里值得保留的区分，是熟悉任务做得更好，与更广泛的认知结论之间的距离。')}</p><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC2884087/">{t('Read the primary study', '阅读原始研究')} ↗</a></div></section>'''
        process = f'''<section class="chapter process-chapter" id="process"><h2>{t('A process can become data.', '过程，也可以成为数据。')}</h2><div class="prose"><p>{t('The web replay is not a screen recording. A Schulte round stores the grid, click events and selected pointer samples. Each click carries its number, time, cell position and error flag. Pointer coordinates are relative to the board, rather than tied to the pixels of one screen.', '网页回放并不是录屏。一次舒尔特练习保存方格、点击事件，以及选取的指针采样。每次点击带着数字、时间、格子位置与错误标记；指针坐标相对于棋盘，而不是绑定某块屏幕的像素。')}</p></div>
          <figure class="event-model"><div><strong>{t('Layout', '布局')}</strong><code>grid[]</code></div><span aria-hidden="true">+</span><div><strong>{t('Actions', '动作')}</strong><code>clicks[]</code></div><span aria-hidden="true">+</span><div><strong>{t('Pointer samples', '指针采样')}</strong><code>mousePath[]</code></div><figcaption>{t('Selected facts about a round, not a video of everything that happened.', '保存的是一轮练习中的部分事实，而不是发生过的一切的录像。')}</figcaption></figure>
          <div class="prose"><p>{t('Playback advances through those events. Between recorded pointer samples, the code interpolates a position. For ordinary ascending rounds, successful clicks determine the next highlighted number. This is a model of the process, with the limits of the data it kept.', '播放时，代码沿着这些事件前进，并在两次指针采样之间插值得到位置。对于普通升序练习，成功点击决定下一个高亮数字。它是根据保留下来的数据重建的过程，也带着这份数据自身的边界。')}</p></div><p class="citation">{src(t('Recording click and pointer events', '记录点击与指针事件'),game,'#L540-L616')} · {src(t('Reconstructing playback', '重建回放'),replay,'#L36-L113')}</p>
          <details class="technical-note"><summary>{t('Two browser clocks, different jobs', '浏览器里的两种时间')}</summary><p>{t('In this code, Schulte elapsed time uses Date.now() differences, while Math response intervals use performance.now(). Web standards distinguish wall-clock time from monotonic measurement time. So the implementation should not be described as using one precision clock everywhere.', '这份代码用 Date.now() 的差值计算舒尔特用时，用 performance.now() 计算心算反应间隔。Web 标准区分日历时间与单调测量时间，因此不能把整个实现说成统一使用同一种精密时钟。')}</p><p class="citation">{src('SchulteGame.tsx',game,'#L540-L588')} · {src('MathGame.tsx',math,'#L394-L411')} · <a href="https://www.w3.org/TR/hr-time-3/">W3C High Resolution Time</a></p></details></section>'''
        storage = f'''<section class="chapter storage-chapter" id="storage"><h2>{t('A record belongs somewhere.', '记录，总有一个归处。')}</h2><div class="prose"><p>{t('Here, that place is the browser. The app reads saved JSON, validates its shape and keeps a bounded recent history before writing it back to localStorage. There is no account-based transfer of this history to the native iOS edition.', '在这里，它属于浏览器。应用读取已保存的 JSON，验证数据结构，保留有上限的近期历史，再写回 localStorage。这份历史不会通过账号自动转移到原生 iOS 版本。')}</p><p>{t('Web Storage is separated by site origin. Returning to the same address in the same browser is different from opening another address or device. Local history is useful context for a practice session; it is not an automatic backup or synchronization service.', 'Web Storage 按站点来源隔离。在同一个浏览器里回到同一个地址，与打开另一个地址或设备，是不同的事。本地历史可以保留练习的上下文，但它不是自动备份或同步服务。')}</p></div><p class="citation">{src(t('History validation and persistence', '历史验证与持久化'),history,'#L152-L178')} · <a href="https://html.spec.whatwg.org/multipage/webstorage.html">WHATWG Web Storage</a></p></section>'''
        runtime = f'''<details class="runtime" id="start"><summary>{t('Source and local running', '源码与本地运行')}</summary><p>{t('The training tasks run in the browser without a model API key. This introduction is a separate static build.', '练习任务在浏览器中运行，无需模型 API key。这份介绍页是独立的静态构建。')}</p><pre><code>npm ci\nnpm run dev</code></pre><p><a href="https://github.com/{config['repository']}">{t('Application source', '应用源码')}</a> · <a href="https://songhaifan.github.io/frankie-brain-ios/">{t('The native iOS edition', '原生 iOS 版本')}</a></p></details>'''
        main = re.search(r'<main\b[^>]*>.*?</main>', old, re.S)
        if not main:
            raise ValueError('Brain source main missing')
        body = f'<main id="main" class="brain-story">{hero}<article class="essay" aria-label="{t("Behind Brain web", "Brain 网页版背后的事")}">{rules}{score}{process}{storage}{runtime}</article></main>'
        old = old[:main.start()] + body + old[main.end():]
        old = re.sub(r'<link[^>]+href="[^\"]*(?:style|landing)\.css[^\"]*"[^>]*>', '', old)
        old = re.sub(r'<script[^>]+src="[^\"]*(?:demo|landing)\.js[^\"]*"[^>]*></script>', '', old)
        old = re.sub(r'<script id="demo-text".*?</script>', '', old, flags=re.S)
        old = re.sub(r'<title>.*?</title>', f'<title>Frankie Brain | {title}</title>', old)
        old = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{H(intro,quote=True)}">', old)
        old = re.sub(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{H(intro,quote=True)}">', old)
        old = re.sub(r'<a href="#games">.*?</a>', f'<a href="#games">{t("The task", "任务")}</a>', old, count=1)
        old = re.sub(r'<a href="#use">.*?</a>', f'<a href="#use">{t("A score", "分数")}</a>', old, count=1)
        old = re.sub(r'<a href="#screens">.*?</a>', f'<a href="#process">{t("The code", "代码")}</a>', old, count=1)
        old = old.replace('</head>', f'<link rel="stylesheet" href="{pre}landing.css?v={digest("landing.css")}"></head>')
        old = old.replace('</body>', f'<script src="{pre}landing.js?v={digest("landing.js")}" defer></script></body>')
        old = old.replace('<body>', '<body class="brain-page">')
        old = old.replace('—', ', ').replace('–', '-')
        path.write_text(old)
