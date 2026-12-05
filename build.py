# Skleja src/app.html + src/peerjs.min.js w jeden plik index.html
import pathlib,re
d=pathlib.Path(__file__).parent
js=(d/'src/peerjs.min.js').read_text()
js=re.sub(r'//# sourceMappingURL=.*','',js).replace('</script','<\\/script')
html=(d/'src/app.html').read_text().replace('<!--PEERJS-->','<script>/* PeerJS 1.5.4, MIT */'+js+'</script>')
(d/'index.html').write_text(html)
print('ok',len(html))
