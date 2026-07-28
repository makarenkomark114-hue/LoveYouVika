from pathlib import Path

html = '''<!DOCTYPE html>
<html lang="ru">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Для Вики — от Марка</title>
  <link rel="stylesheet" href="styles.css" />
</head>
<body>
  <div class="cursor-glow"></div>
  <div class="noise"></div>
  <canvas id="bg-particles"></canvas>
  <div id="hearts-layer"></div>
  <div class="scroll-progress"></div>

  <header class="topbar">
    <a class="brand" href="#home">Mарк ♥ Вика</a>
    <nav>
      <a href="#story">История</a>
      <a href="#love">Люблю</a>
      <a href="#promise">Обещания</a>
      <a href="#message">Послание</a>
    </nav>
  </header>

  <main>
    <section class="section hero" id="home">
      <div class="hero-copy reveal">
        <p class="eyebrow">Для моей любимой Вики</p>
        <h1>Вика, этот сайт — маленькая часть того, что я хочу сказать тебе.</h1>
        <p class="hero-text">Я сделал его не для слов на бумаге, а для чувств, которые живут во мне каждый день. Когда я смотрю на тебя, я понимаю, что любовь — это не только красивые моменты, а ещё и нежность, терпение, смех и чувство, что рядом с тобой я хочу быть лучше.</p>
        <div class="btn-row">
          <a class="btn btn-primary" href="#story">Открыть нашу историю</a>
          <a class="btn btn-ghost" href="#message">Прочитать послание</a>
        </div>
      </div>

      <div class="glass-card hero-card reveal">
        <div>
          <div class="quote-mark">“</div>
          <div class="stamp">Моя самая любимая девушка</div>
          <h3>Ты — светлое место в моём мире, и я хочу беречь это чувство как самое драгоценное.</h3>
          <p>Я не знаю, как лучше выразить всё, что ты для меня значишь, но этот сайт — попытка сделать это чуть теплее, чуть нежнее и чуть честнее.</p>
        </div>
        <div class="story-badge">💫 Я люблю тебя безусловно</div>
      </div>
    </section>

    <div class="divider">
      <svg viewBox="0 0 1440 120" preserveAspectRatio="none">
        <path d="M0,96 C180,40 360,40 540,80 C720,120 900,120 1080,80 C1260,40 1380,40 1440,60 L1440,120 L0,120 Z" fill="rgba(255,255,255,0.08)"></path>
      </svg>
    </div>

    <section class="section" id="story">
      <div class="section-head reveal">
        <div>
          <div class="subline">Наша история</div>
          <h2>Как всё началось</h2>
        </div>
      </div>
      <div class="story-grid">
        <div class="glass-card story-card reveal">
          <div class="story-badge">🪁 В лагере на качелях</div>
          <p>Я помню тот день, как будто он живёт во мне до сих пор. Мы познакомились в лагере, и всё началось с простого, но очень важного момента — с качелей, с улыбки, с того самого взгляда, после которого стало понятно, что я хочу узнать тебя лучше.</p>
          <p>Тогда я ещё не понимал, насколько сильно эта встреча изменит мою жизнь. Но с тех пор в моём сердце появился человек, рядом с которым хочется быть счастливым, спокойным и настоящим.</p>
        </div>
        <div class="glass-card story-card reveal">
          <div class="story-badge">💞 Почему этот день особенный</div>
          <p>Для меня этот день — не просто воспоминание. Это начало истории, в которой ты стала самым светлым и дорогим человеком. Я ценю каждую нашу встречу, каждый разговор, каждую улыбку, каждое мгновение, когда рядом была ты.</p>
          <p>Я люблю тебя не за идеальность, а за то, что рядом с тобой я чувствую себя живым, спокойным и нужным. И мне очень хочется, чтобы эта история продолжалась ещё долго, красиво и по-настоящему.</p>
        </div>
      </div>
    </section>

    <section class="section" id="love">
      <div class="section-head reveal">
        <div>
          <div class="subline">За что я тебя люблю</div>
          <h2>Мои искренние слова</h2>
        </div>
      </div>
      <div class="love-grid">
        <article class="glass-card love-card reveal">
          <div class="icon-bubble">✨</div>
          <h3>Ты даришь свет</h3>
          <p>Ты умеешь делать даже самые обычные дни особенными. С тобой даже тишина становится уютной.</p>
        </article>
        <article class="glass-card love-card reveal">
          <div class="icon-bubble">🌷</div>
          <h3>Ты — моя опора</h3>
          <p>Ты для меня не просто любимая девушка. Ты человек, к которому я хочу возвращаться снова и снова.</p>
        </article>
        <article class="glass-card love-card reveal">
          <div class="icon-bubble">💖</div>
          <h3>Ты — моя нежность</h3>
          <p>Я люблю твою улыбку, твой голос, твою заботу, твою душу и всё то, что делает тебя такой особенной.</p>
        </article>
      </div>
    </section>

    <section class="section">
      <div class="glass-card thanks-card reveal">
        <div>
          <div class="subline">Спасибо тебе</div>
          <blockquote>Вика, спасибо тебе за твою доброту, за твою улыбку, за твою поддержку, за то, что ты есть в моей жизни и делаешь её лучше.</blockquote>
        </div>
        <div>
          <ul class="mini-list">
            <li>За то, что ты умеешь делать меня счастливым.</li>
            <li>За то, что ты вдохновляешь меня быть лучше.</li>
            <li>За каждое мгновение, которое я хочу помнить.</li>
            <li>За то, что я могу быть рядом с тобой и чувствовать любовь по-настоящему.</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="section" id="promise">
      <div class="section-head reveal">
        <div>
          <div class="subline">Мои обещания</div>
          <h2>То, что я хочу сказать тебе честно</h2>
        </div>
      </div>
      <div class="promise-grid">
        <article class="glass-card promise-card reveal">
          <h3>Я обещаю беречь тебя</h3>
          <p>Я буду беречь наши чувства, нашу нежность и всё то, что делает нас особенными.</p>
        </article>
        <article class="glass-card promise-card reveal">
          <h3>Я обещаю быть рядом</h3>
          <p>В хороших днях и в трудных — я хочу быть рядом, поддерживать и не оставлять тебя одну.</p>
        </article>
        <article class="glass-card promise-card reveal">
          <h3>Я обещаю помнить</h3>
          <p>Я всегда буду помнить, как важна ты для меня, и ценить каждый момент рядом с тобой.</p>
        </article>
        <article class="glass-card promise-card reveal">
          <h3>Я обещаю любить</h3>
          <p>Я буду любить тебя искренне, тепло и по-настоящему — каждый день, снова и снова.</p>
        </article>
      </div>
    </section>

    <section class="section" id="message">
      <div class="glass-card message-card reveal">
        <p>Вика, я люблю тебя очень сильно. Я ценю тебя за твою душу, за твою улыбку, за твоё присутствие в моей жизни. Ты — не просто важная часть моего мира, ты — его самое красивое и самое светлое чувство. Я хочу, чтобы мы были счастливы вместе, чтобы рядом с тобой у меня было тепло, спокойно и светло. И я буду делать всё, чтобы эта любовь оставалась живой, чистой и настоящей.</p>
      </div>
    </section>

    <section class="section final-screen">
      <div class="reveal">
        <h2>Вика, спасибо, что ты есть в моей жизни. Я люблю тебя. ❤️</h2>
      </div>
    </section>
  </main>

  <script src="script.js"></script>
</body>
</html>
'''

Path('index.html').write_text(html, encoding='utf-8')
print('rewritten')
