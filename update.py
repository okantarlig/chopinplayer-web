import re
import os

with open('chopinplayerprivacy.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace Chopin with Hera
html = html.replace('Chopin Player', 'Hera Player')
html = html.replace('Chopin', 'Hera')
html = html.replace('chopin', 'hera')
html = html.replace('viona_player_icon.png', 'hera-icon.png')
html = html.replace('viona_player_text_logo.png', 'hera-text-logo.png')

# Add the navigation menu
nav_html = """
      <nav style="display: flex; gap: 20px; margin-bottom: 20px; font-weight: 600; border-bottom: 1px solid var(--line); padding-bottom: 16px;">
        <a href="chopinplayerprivacy.html" style="color: var(--primary);">Gizlilik Politikasi</a>
        <a href="chopinplayersupport.html" style="color: var(--muted);">Destek ve SSS</a>
      </nav>
"""
if '<nav style=' not in html:
    html = html.replace('<main class="wrap">', '<main class="wrap">\n' + nav_html)

with open('chopinplayerprivacy.html', 'w', encoding='utf-8') as f:
    f.write(html)

# Now create chopinplayersupport.html based on the modified privacy page
support_html = html

# Modify the navigation styles to highlight Support
support_html = support_html.replace(
    '<a href="chopinplayerprivacy.html" style="color: var(--primary);">Gizlilik Politikasi</a>',
    '<a href="chopinplayerprivacy.html" style="color: var(--muted);">Gizlilik Politikasi</a>'
)
support_html = support_html.replace(
    '<a href="chopinplayersupport.html" style="color: var(--muted);">Destek ve SSS</a>',
    '<a href="chopinplayersupport.html" style="color: var(--primary);">Destek ve SSS</a>'
)

# Replace the title and descriptions
support_html = support_html.replace('Hera Player - Gizlilik Politikasi', 'Hera Player - Destek ve SSS')
support_html = support_html.replace('Hera Player resmi gizlilik politikasi', 'Hera Player destek, sikca sorulan sorular ve iletisim bilgileri.')
support_html = support_html.replace('Gizlilik Politikasi', 'Destek ve SSS', 1) # first instance in chips

# Keep the hero section, replace the rest of the body
hero_end_index = support_html.find('</section>', support_html.find('<section class="hero"')) + len('</section>')

support_body = """
      <section class="grid">
        <article class="card">
          <h2>Hizli Baglantilar</h2>
          <div class="kv">
            <div>Gizlilik Politikasi</div>
            <div><a href="https://okantarlig.github.io/chopinplayer-web/chopinplayerprivacy.html">Politikayi Goruntule</a></div>
            <div>Uygulama</div>
            <div>Hera Player (Android)</div>
          </div>
        </article>

        <article class="card">
          <h2>Iletisim</h2>
          <div class="kv">
            <div>Destek E-posta</div>
            <div><a href="mailto:heramediaapps@gmail.com">heramediaapps@gmail.com</a></div>
          </div>
          <a class="cta" href="mailto:heramediaapps@gmail.com?subject=Hera%20Player%20Support">Destek Talebi Olustur</a>
        </article>
      </section>

      <section class="card policy">
        <h2>Sikca Sorulan Sorular (SSS)</h2>
        <p class="lead">
          Hera Player kullanimiyla ilgili en cok merak edilen sorularin yanitlari asagidadir.
        </p>

        <div class="section">
          <h3>Playlist nasil eklerim?</h3>
          <p>
            Uygulmanin ilk acilisinda dogrudan kullanici ekleme ekrani acilir. 
            Aksi durumda, ana menude ust tarafta bulunan "Kullanici Ekle" seceneginden eklenebilir.
          </p>
        </div>
        
        <div class="section">
          <h3>Neden kanallar acilmiyor?</h3>
          <p>
            Hera Player sadece bir medya oynaticidir, herhangi bir kanal veya yayin barindirmaz. 
            Kanallarin acilmamasi durumunda eklemis oldugunuz oynatma listesini veya saglayicinizi 
            kontrol etmeniz gerekmektedir.
          </p>
        </div>
      </section>

      <p class="footer">
        Not: Kullanim Kosullari ve DMCA bildirimi uygulama icinde de erisilebilir.
        Oynattiginiz playlist ve yerel medya dosyalarinin yasal haklari kullanici sorumlulugundadir.
      </p>
    </main>
  </body>
</html>
"""

# Stitch it together
support_html = support_html[:hero_end_index] + "\n" + support_body

# Replace chip in support html
support_html = support_html.replace('<span class="chip">Gizlilik Politikasi</span>', '<span class="chip">Destek ve SSS</span>')

with open('chopinplayersupport.html', 'w', encoding='utf-8') as f:
    f.write(support_html)

print("HTML pages updated and generated successfully.")
