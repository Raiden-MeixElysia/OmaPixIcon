"""Icon requests from GitHub issues (#2: edneymatias)."""
from pix import icon


@icon('ai.storyteller.photocraft', ['photocraft', 'photocraft-bin', 'PhotoCraft'], 'graphics', 'PhotoCraft')
def photocraft(c):
    # white kitsune head on a blue disc, three tails fanning behind
    c.circle(16, 16, 13, 'B')
    c.bevel(['B'])
    c.poly([(7, 6), (12, 12), (8, 14)], 'W')          # left ear
    c.poly([(25, 6), (20, 12), (24, 14)], 'W')        # right ear
    c.poly([(8, 11), (24, 11), (24, 17), (16, 27), (8, 17)], 'W')
    c.poly([(9, 8), (11, 11), (9, 12)], 'p')
    c.poly([(23, 8), (21, 11), (23, 12)], 'p')
    c.rect(11, 15, 13, 16, 'K'); c.rect(19, 15, 21, 16, 'K')
    c.px(12, 15, 'b'); c.px(20, 15, 'b')
    c.rect(15, 23, 16, 24, 'K')
    c.hline(10, 13, 19, 'w'); c.hline(18, 21, 19, 'w')
    c.outline()


@icon('dbx', ['dbx-bin', 'DBX', 'io.github.dbx'], 'dev', 'DBX')
def dbx(c):
    # stacked database discs with a violet X cutting through
    for y in (19, 12, 5):
        c.ellipse(12, y + 6, 9, 3.5, '6')
        c.rect(3, y + 3, 20, y + 6, 'B')
        c.ellipse(12, y + 3, 9, 3.5, 'B')
        if y != 19:
            c.arc(12, y + 6, 9, 7.8, 20, 160, 'K')
    c.ellipse(12, 8, 9, 3.5, 'b')
    c.bevel(['B'], dark=False)
    c.line(18, 11, 26, 27, 'M', 3)
    c.line(26, 11, 18, 27, 'm', 3)
    c.outline()


@icon('dens-odontologia', ['dens', 'app.oiana.com.br', 'oiana'], 'web', 'Dens Odontologia')
def dens(c):
    # pink pulse disc with a white lightning bolt
    c.circle(16, 16, 13, 'P')
    c.ring(16, 16, 13, 11, 'p')
    c.bevel(['P'])
    c.poly([(18, 5), (9, 18), (15, 18), (13, 27), (23, 13), (17, 13), (20, 5)], 'W')
    c.outline()


@icon('f1multiviewer', ['f1multiviewer-bin', 'multiviewer', 'multiviewer-for-f1', 'MultiViewer for F1'],
      'media', 'MultiViewer for F1')
def f1mv(c):
    # red race tile with the white "MV" brushstroke
    c.rrect(3, 5, 28, 26, 'R', 3)
    c.bevel(['R'])
    pts = [(7, 21), (10, 11), (13, 19), (16, 11), (19, 19), (24, 9)]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        c.line(x0, y0, x1, y1, 'W', 2)
    c.hline(5, 26, 24, '1')
    c.outline()


@icon('herdr-gpui', ['herdr-app', 'herdr', 'so.pen.herdr-gpui', 'Herdr'], 'dev', 'Herdr')
def herdr(c):
    # ram's head (a herder's flock) on a cream disc
    c.circle(16, 16, 13, 'W')
    c.bevel(['W'])
    c.poly([(7, 12), (17, 9), (24, 12), (24, 25), (13, 25), (11, 19), (6, 18)], 'k')
    c.circle(19, 14, 4.5, 'S')
    c.circle(19, 14, 2.5, 'k')
    c.px(19, 14, 'S')
    c.rect(10, 13, 11, 13, 'W')     # eye
    c.hline(7, 9, 16, 'S')           # muzzle
    c.outline()


@icon('ichatr', ['app.ichatr.com.br', 'ichatr-webapp'], 'chat', 'iChatr')
def ichatr(c):
    # round blue chat bubble with a sharp lower-right tail
    c.circle(15, 15, 12, 'B')
    c.rect(15, 15, 27, 27, 'B')
    c.rrect(15, 15, 27, 27, 'B', 0)
    c.bevel(['B'])
    c.ellipse(11, 9, 3, 1.5, 'b')
    c.rect(9, 14, 11, 16, 'W'); c.rect(14, 14, 16, 16, 'W'); c.rect(19, 14, 21, 16, 'W')
    c.outline()


@icon('integrador', ['integrador.dentaluni.com.br', 'dentaluni'], 'web', 'Integrador')
def integrador(c):
    # wine-red tile with a white infinity loop
    c.rrect(3, 5, 28, 26, 'R', 2)
    c.replace('R', '1')
    c.rect(3, 5, 28, 6, 'R')
    c.ring(11, 16, 6, 3, 'W')
    c.ring(21, 16, 6, 3, 'W')
    c.rect(15, 14, 17, 18, '1')
    c.line(14, 19, 18, 13, 'W', 2)
    c.px(12, 21, '1')
    c.outline()


@icon('n8n', ['n8n-dentaluni', 'n8n-ichatr', 'n8n-desktop', 'n8n-webapp', 'n8n.io', 'n8n-cloud'], 'dev', 'n8n')
def n8n(c):
    # workflow: three chained nodes branching into two
    c.line(6, 16, 20, 16, 'P', 2)
    c.line(18, 16, 23, 9, 'P', 2)
    c.line(18, 16, 23, 23, 'P', 2)
    for x, y in ((6, 16.5), (13.5, 16.5), (24, 9), (24, 24)):
        c.circle(x, y, 3.5, 'P')
        c.circle(x, y, 1.5, 'W')
    c.bevel(['P'])
    c.outline()


@icon('chatwoot', ['chatwoot-desktop', 'app.chatwoot.com', 'chatwoot-webapp'], 'chat', 'Chatwoot')
def chatwoot(c):
    # blue disc holding a white bubble whose tail points down-left
    c.circle(16, 16, 13, 'B')
    c.bevel(['B'])
    c.circle(16.5, 15, 7.5, 'W')
    c.poly([(9, 17), (14, 21), (8, 24)], 'W')
    c.hline(13, 19, 14, 'w'); c.hline(13, 17, 17, 'w')
    c.outline()


@icon('omaland', ['bobbynicholas.omaland', 'omarchy-omaland'], 'omarchy', 'Omaland')
def omaland(c):
    # Omarchy window with live-preview bars and a settings gear
    c.rrect(3, 4, 26, 23, 'k', 2)
    c.rect(3, 4, 26, 7, 'A')
    c.px(5, 5, 'a'); c.px(7, 5, 'a')
    c.rect(6, 10, 15, 16, '0')
    c.frame(6, 10, 15, 16, 'A')
    c.hline(18, 23, 11, 's'); c.hline(18, 22, 14, 's'); c.hline(6, 14, 20, 's')
    # gear badge, lower right
    for a, b in ((0, -6), (0, 6), (-6, 0), (6, 0), (-4, -4), (4, 4), (-4, 4), (4, -4)):
        c.circle(22 + a * .8, 22 + b * .8, 1.8, 'S')
    c.circle(22, 22, 4.5, 'S')
    c.bevel(['S'])
    c.circle(22, 22, 2, 'k')
    c.outline()


@icon('org.vinegarhq.Sober', ['sober', 'Sober', 'auto_sober', 'autosober', 'roblox', 'vinegar',
                              'org.vinegarhq.Vinegar'], 'games', 'Sober')
def sober(c):
    # tilted green block with a square window (Roblox-style)
    c.poly([(9, 2.5), (29.5, 8), (23, 29.5), (2.5, 24)], 'G')
    c.bevel(['G'])
    c.poly([(14.5, 11), (21, 13), (19.5, 19.5), (13, 17.5)], '4')
    c.poly([(9, 2.5), (29.5, 8), (29, 10), (8.5, 4.5)], 'g')
    c.outline()


@icon('rawmakase', ['rawmakase-bin', 'RAWmakase'], 'photo', 'RAWmakase')
def rawmakase(c):
    # a maki roll: nori ring, rice, and a salmon centre shaped like an aperture
    c.circle(16, 16, 13, 'k')
    c.ring(16, 16, 13, 12, 's')
    c.circle(16, 16, 10, 'W')
    c.bevel(['W'], dark=False)
    c.circle(16, 16, 6, 'O')
    for a in range(0, 360, 60):
        c.arc(16, 16, 6, 3, a, a + 22, 'o')
    c.circle(16, 16, 2, '2')
    c.outline()


@icon('startdrive', ['io.github.bmaltais.startdrive', 'StartDrive'], 'cloud', 'StartDrive')
def startdrive(c):
    # lavender cloud with an upload arrow
    c.circle(11, 18, 7, 'm')
    c.circle(18, 13, 8.5, 'm')
    c.circle(24, 19, 5.5, 'm')
    c.rect(6, 19, 26, 24, 'm')
    c.rrect(5, 16, 28, 24, 'm', 3)
    c.bevel(['m'])
    c.rect(16, 13, 17, 22, 'k')
    c.poly([(12.5, 17), (16.5, 11.5), (20.5, 17)], 'k')
    c.outline()


@icon('zapfast', ['zapfast-bin', 'ZapFast'], 'chat', 'ZapFast')
def zapfast(c):
    # green ring with a dark speech bubble inside (a fast WhatsApp client)
    c.circle(16, 16, 13, 'G')
    c.bevel(['G'])
    c.circle(16, 15.5, 8, 'k')
    c.circle(16, 15.5, 6, '4')
    c.poly([(9, 19), (12, 22), (7, 25)], 'k')
    c.poly([(19, 9), (14, 16), (17, 16), (14, 22), (20, 14), (17, 14)], 'y')
    c.outline()


@icon('io.github.lgse.Strata', ['strata', 'Strata'], 'utility', 'Strata')
def strata(c):
    # hexagonal "S" made of two folded layers
    c.poly([(16, 2.5), (28, 9), (28, 23), (16, 29.5), (4, 23), (4, 9)], 'W')
    c.bevel(['W'])
    c.poly([(16, 7), (24, 11.5), (24, 15), (12, 15), (12, 13), (16, 11), (20, 13), (20, 12.5), (16, 10.3),
            (8, 14.5), (8, 11.5)], 'k')
    c.poly([(16, 25), (8, 20.5), (8, 17), (20, 17), (20, 19), (16, 21), (12, 19), (12, 19.5), (16, 21.7),
            (24, 17.5), (24, 20.5)], 'k')
    c.outline()


# ---- #4: Raiden-MeixElysia

@icon('com.zacharyzhang.elyterminal', ['elyterminal', 'ely-terminal', 'ELYTerminal'], 'dev', 'ELYTerminal')
def elyterminal(c):
    # pink-haired girl peeking over a terminal she holds up
    c.circle(16, 10.5, 8, 'P')                  # hair
    c.rect(7, 10, 10, 22, 'P'); c.rect(22, 10, 25, 22, 'P')   # side locks
    c.rect(10, 9, 22, 17, 'p')                  # face
    c.rect(10, 6, 22, 9, 'P')                   # fringe
    c.px(12, 9, 'P'); c.px(16, 9, 'P'); c.px(20, 9, 'P')
    c.rect(12, 12, 13, 14, '7'); c.rect(19, 12, 20, 14, '7')  # eyes
    c.px(12, 12, 'W'); c.px(19, 12, 'W')
    c.px(11, 15, 'r'); c.px(21, 15, 'r')        # blush
    c.px(21, 6, 'Y'); c.px(22, 7, 'Y')          # hair clip
    c.bevel(['P'])
    c.rrect(6, 17, 26, 27, 'k', 1)              # terminal
    c.frame(6, 17, 26, 27, 'K')
    c.sprite(9, 20, """
        P.....
        .P....
        P..PPP
    """)
    c.rect(5, 19, 6, 21, 'p'); c.rect(26, 19, 27, 21, 'p')    # hands
    c.outline()


@icon('hplip', ['hp-toolbox', 'hp_logo', 'hplip-gui', 'hp-device-manager', 'HP Device Manager'],
      'system', 'HP Device Manager')
def hplip(c):
    # blue globe with the italic white "hp"
    c.circle(16, 16, 13, 'B')
    c.ring(16, 16, 13, 11.5, '6')
    c.bevel(['B'])
    c.ellipse(11, 9, 5, 2, 'b')
    c.poly([(10, 8), (13, 8), (9, 25), (6, 25)], 'W')          # h stem
    c.poly([(11, 15), (17, 15), (15, 23), (12, 23), (13.5, 17.5), (10.5, 17.5)], 'W')
    c.poly([(19, 13), (22, 13), (18, 29), (15, 29)], 'W')      # p stem
    c.poly([(20, 15), (26, 15), (24, 23), (17, 23), (18, 20.5), (21.5, 20.5), (22.5, 17.5), (19.5, 17.5)], 'W')
    c.outline()


# ---- #5: Raiden-MeixElysia

@icon('cindy', ['com.xd.cindy', 'com.xd.cindy.user', 'com.xd.cindy.user.h69297e92b23bcb60',
                'com.xd.cindy.user.h8609ee36a00658b1', 'Cindy', 'cindy-user'], 'dev', 'Cindy')
def cindy(c):
    # dark-haired girl on a red disc, black cat peeking from the lower left
    c.circle(16, 16, 13, 'R')
    c.bevel(['R'])
    c.circle(17, 12.5, 8.5, 'k')                # hair crown
    c.rect(9, 12, 25, 23, 'k')                  # hair falling to the shoulders
    c.poly([(24, 8), (28.5, 13), (27, 21), (25, 23)], 'k')   # windswept strands
    c.rrect(12, 11, 22, 21, 'p', 2)             # face
    c.hline(13, 21, 21, 'k'); c.hline(14, 20, 21, 'p')       # chin
    c.rect(11, 8, 23, 11, 'k')                  # fringe
    c.pixels([(13, 12), (16, 12), (17, 12), (20, 12), (22, 12), (22, 13)], 'k')
    c.pixels([(15, 6), (16, 6), (17, 6), (18, 7), (19, 7), (24, 10), (25, 11), (26, 13)], '6')  # blue sheen
    c.rect(13, 14, 15, 16, 'O'); c.rect(18, 14, 20, 16, 'O')  # amber eyes
    c.px(15, 15, 'k'); c.px(20, 15, 'k')
    c.px(13, 14, 'W'); c.px(18, 14, 'W')
    c.px(13, 18, 'r'); c.px(20, 18, 'r')        # blush
    c.hline(16, 17, 19, '9')                    # mouth
    c.rect(15, 22, 18, 23, 'p')                 # neck
    c.rrect(10, 24, 26, 28, 'W', 2)             # sweater
    c.hline(11, 25, 27, 'w')
    # black cat on her shoulder
    c.rrect(3, 20, 12, 27, 'K', 2)
    c.poly([(3.5, 21.5), (4, 16.5), (7.5, 20)], 'K')
    c.poly([(8, 20), (11.5, 16.5), (12, 21.5)], 'K')
    c.rect(5, 23, 6, 24, 'Y'); c.rect(9, 23, 10, 24, 'Y')
    c.px(5, 23, 'W'); c.px(9, 23, 'W')
    c.hline(4, 11, 26, 'R')                     # red collar
    c.px(7, 27, 'Y')
    c.outline()


# ---- #6: Raiden-MeixElysia

@icon('alma', ['Alma', 'alma-native', 'alma-desktop', 'alma.now', 'com.yetone.alma'], 'ai', 'Alma')
def alma(c):
    # ink line-art manga girl on a white tile: bob haircut, leaf clip, sailor collar
    c.rrect(3, 3, 28, 28, 'W', 4)
    c.bevel(['W'])
    # hair: ink silhouette, soft grey fill, two strand lines
    c.circle(16, 14.5, 9, 'K'); c.rect(7, 14, 25, 24, 'K')
    c.circle(16, 14.5, 8, 'w'); c.rect(8, 14, 24, 23, 'w')
    c.line(15, 7, 12, 11, 'K'); c.line(18, 7, 21, 11, 'K')
    c.rect(8, 21, 9, 23, 'K'); c.rect(23, 21, 24, 23, 'K')   # shadowed ends of the bob
    # face with a jagged fringe
    c.rrect(11, 12, 21, 23, 'W', 2)
    c.vline(10, 15, 22, 'K'); c.vline(22, 15, 22, 'K')
    c.pixels([(11, 12), (11, 13), (12, 12), (14, 12), (14, 13), (15, 12), (17, 12), (18, 12), (18, 13),
              (20, 12), (21, 12), (21, 13)], 'w')
    c.pixels([(11, 14), (12, 13), (13, 13), (15, 13), (16, 13), (17, 13), (19, 13), (20, 13), (21, 14)], 'K')
    # big eyes with a highlight
    for x in (12, 18):
        c.rect(x, 15, x + 2, 18, 'K')
        c.px(x, 15, 'W'); c.px(x + 1, 18, 'S')
    c.px(16, 20, 'K')                           # mouth
    c.hline(13, 19, 23, 'w')                    # jaw shadow
    # neck and sailor collar
    c.vline(14, 23, 25, 'K'); c.vline(18, 23, 25, 'K')
    c.poly([(13, 25), (19.5, 25), (16, 28.5)], 'K')
    c.line(9, 28, 13, 25, 'K'); c.line(23, 28, 19, 25, 'K')
    # green leaf clip on her left
    c.sprite(20, 7, """
        .G.G.
        GgGgG
        .GgG.
        ..G..
    """)
    c.outline()


# ---- #8: Raiden-MeixElysia

@icon('unreal-engine', ['unreal-engine-5.8', 'unrealengine', 'UnrealEditor', 'EditorAppIcon', 'ue5editor',
                        'com.epicgames.UnrealEngine'], 'games', 'Unreal Engine')
def unreal_engine(c):
    # white blackletter U on a dark disc, thin inner ring
    c.circle(16, 16, 13, 'k')
    c.bevel(['k'])
    c.ring(16, 16, 11, 10, 'S')
    c.sprite(9, 8, """
        ..W.......W....
        .WWW.....WWW...
        WWWWW...WWWWW..
        .WWWW...WWWW...
        ..WWW...WWWW...
        ..WWW...WWWW...
        ..WWW...WWWW...
        ..WWW...WWWW...
        ..WWW...WWWW...
        ..WWWW..WWWW..W
        ..WWWWWWWWWW.WW
        ...WWWWWWWWWWW.
        ....WWWWWWWWW..
        .....WWWWWW....
    """)
    c.outline()


@icon('puredata', ['pd', 'pd-gui', 'pd-l2ork', 'purr-data', 'info.puredata.Pd', 'Pure Data'], 'audio', 'Pure Data')
def puredata(c):
    # the patch window: green bang button tethered to a "Pd" object box
    c.rect(3, 14, 28, 27, 'W')
    c.bevel(['W'])
    c.rect(3, 14, 5, 15, 'k'); c.rect(26, 14, 28, 15, 'k')        # inlet tabs
    c.rect(3, 26, 5, 27, 'k')                                      # outlet tab
    c.sprite(9, 17, """
        kkkkk......kk
        kkkkkk.....kk
        kk..kk.....kk
        kk..kk..kkkkk
        kkkkkk.kkkkkk
        kkkkk..kk..kk
        kk.....kk..kk
        kk.....kkkkkk
        kk......kkkkk
    """)
    c.rect(3, 3, 11, 10, 'G')
    c.bevel(['G'])
    c.circle(7, 6.5, 2.5, 'g')
    c.ring(7, 6.5, 3, 2, 'k')
    c.vline(7, 11, 13, 'k')
    c.outline()


# ---- #9: Raiden-MeixElysia

@icon('t3code', ['com.t3tools.T3Code', 't3code-bin', 't3code-nightly', 't3code-nightly-bin', 'T3 Code'],
      'ai', 'T3 Code')
def t3code(c):
    # silver "T3" on a black rounded tile
    c.rrect(4, 4, 28, 28, 'k', 4)
    c.bevel(['k'])
    c.sprite(7, 10, """
        WWWWWWWWW.WWWWWWWW
        WWWWWWWWW.WWWWWWWW
        WWWWWWWWW.....WWW.
        ...WWW.......WWW..
        ...WWW......WWW...
        ...WWW.....WWWWWW.
        ...WWW.....WWWWWWW
        ...www.........www
        ...www....www..www
        ...www....wwwwwwww
        ...www.....wwwwww.
    """)
    c.outline()


# ---- #10: Raiden-MeixElysia

@icon('uu-remote-linux', ['uuremote-viewer', 'uu-remote-linux-viewer', 'uuremote-server', 'UU Remote Linux'],
      'network', 'UU Remote Linux')
def uu_remote_linux(c):
    # cyan monitor, a white arrow reaching into its blue screen
    c.rrect(3, 5, 28, 21, 'C', 2)
    c.bevel(['C'])
    c.rect(5, 7, 26, 19, 'B')
    c.rect(14, 22, 17, 24, '5')
    c.rrect(9, 25, 22, 26, 'C', 1)
    c.sprite(11, 8, """
        ....WWWWWW
        ....WWWWWW
        .......WWW
        ......WWWW
        .....WW.WW
        ....WW..WW
        ...WW.....
        ..WW......
        .WW.......
        WW........
    """)
    c.outline()


# ---- #11: edneymatias (Omarchy 4.6 RC1 apps)

@icon('omarchy-agent-agy', ['org.omarchy.agy', 'antigravity', 'google-antigravity'], 'ai', 'Antigravity')
def agy(c):
    # a blue arch, flared at the feet like the Antigravity mark
    def bell(top, bot, w0, w1, p, col):
        for y in range(top, bot + 1):
            t = (y - top) / (bot - top)
            h = w0 + (w1 - w0) * t ** p
            c.hline(int(round(15.5 - h)), int(round(15.5 + h)), y, col)
    c.ellipse(15.5, 12, 7, 8, 'B')
    bell(12, 27, 7, 12.5, 2.2, 'B')
    c.ellipse(15.5, 15, 2.5, 5, '.')
    bell(15, 28, 2.5, 6.5, 2.0, '.')
    c.bevel(['B'])
    c.outline()


@icon('omarchy-agent-freebuff', ['org.omarchy.freebuff', 'freebuff', 'codebuff'], 'ai', 'Freebuff')
def freebuff(c):
    # blue rounded square with a dark blocky F
    c.rrect(3, 4, 28, 27, 'B', 4)
    c.bevel(['B'])
    c.rect(9, 9, 22, 12, 'k')
    c.rect(9, 9, 12, 22, 'k')
    c.rect(13, 16, 19, 19, 'k')
    c.outline()


@icon('omarchy-agent-kilo', ['org.omarchy.kilo', 'kilo', 'kilocode', 'kilo-code'], 'ai', 'Kilo')
def kilo(c):
    # blue frame around blocky pixel glyphs
    c.rect(3, 3, 28, 28, 'B')
    c.rect(6, 6, 25, 25, 'k')
    c.bevel(['B'])
    c.text(9, 8, 'K1', 'b', font=3, scale=2)
    c.hline(9, 22, 21, 'B')
    c.hline(9, 16, 23, 'B')
    c.outline()


@icon('omarchy-agent-ori', ['org.omarchy.ori', 'ori'], 'ai', 'Ori')
def ori(c):
    # a fat blue "O" whose tail kicks out to the lower right
    c.ellipse(14, 14, 11, 10, 'B')
    c.ellipse(13, 14, 5, 4, '.')
    c.poly([(14, 20), (28, 16), (28, 27), (22, 27)], 'B')
    c.bevel(['B'])
    c.outline()


@icon('omarchy-agent-pi', ['org.omarchy.pi', 'pi-agent', 'pi-coding-agent'], 'ai', 'Pi')
def pi_agent(c):
    # blue stacked blocks forming a pixel "P" with a foot
    c.rect(3, 3, 28, 10, 'B')
    c.rect(3, 11, 10, 28, 'B')
    c.rect(18, 11, 28, 18, 'B')
    c.rect(21, 19, 28, 28, 'B')
    c.bevel(['B'])
    c.outline()


@icon('omarchy-browser', ['Omarchy Browser'], 'omarchy', 'Browser')
def omarchy_browser(c):
    # blue globe: meridians, and a lilac band along the equator
    c.circle(16, 16, 13, 'B')
    c.bevel(['B'])
    c.ellipse(16, 16, 6, 13, '6')
    c.ellipse(16, 16, 4, 12, 'B')
    c.vline(16, 4, 27, '6')
    c.rect(4, 14, 27, 17, 'm')
    c.hline(5, 26, 17, 'M')
    c.outline()


@icon('omarchy-game-vibes', ['Game Vibes', 'game-vibes', 'omarchy-games-vibes'], 'games', 'Game Vibes')
def game_vibes(c):
    # dark handheld: speaker slits, a blue screen with an invader, purple keys
    c.rrect(5, 3, 26, 28, 'k', 3)
    c.hline(9, 22, 6, 's')
    c.hline(9, 22, 8, 's')
    c.rect(8, 10, 23, 19, 'B')
    c.hline(8, 23, 10, 'b')
    c.sprite(10, 11, """
        ..#....#..
        ...#..#...
        ..######..
        .##.##.##.
        ##########
        #.######.#
        #.#....#.#
        ...##.##..
    """, {'#': 'k'})
    c.rect(13, 22, 18, 22, 'S')
    for x in (8, 11, 14, 17, 20):
        c.rect(x, 24, x + 1, 27, 'M')
    c.outline()


@icon('omasudo', ['system-lock-screen', 'Omasudo'], 'omarchy', 'Omasudo')
def omasudo(c):
    # accent padlock: grey shackle, keyhole in the body
    c.ring(16, 11, 8, 4, 'w')
    c.rect(8, 11, 24, 13, '.')
    c.rect(8, 12, 11, 14, 'w'); c.rect(21, 12, 24, 14, 'w')
    c.rrect(5, 13, 26, 28, 'A', 2)
    c.bevel(['A'])
    c.circle(16, 19, 2, 'K')
    c.rect(15, 20, 16, 24, 'K')
    c.outline()


@icon('openbot', ['OpenBot', 'openbot-bin', 'openbot-appimage'], 'ai', 'OpenBot')
def openbot(c):
    # lilac robot head with two scribbled black eyes
    c.vline(16, 4, 6, 'K')
    c.rrect(3, 7, 28, 28, 'M', 5)
    c.bevel(['M'])
    for cx in (10, 21):
        c.circle(cx, 17, 4, 'K')
        c.px(cx - 2, 15, 'S')
    c.outline()


@icon('ai.lastrefuge.Overlook', ['overlook', 'Overlook'], 'media', 'Overlook')
def overlook(c):
    # dark disc, cream ring, a mountain ridge and an orange sun
    c.circle(16, 16, 13, 'W')
    c.circle(16, 16, 10, 'k')
    c.line(7, 21, 13, 16, 'W', 2)
    c.line(13, 16, 18, 20, 'W', 2)
    c.line(18, 20, 22, 17, 'W', 2)
    c.line(22, 17, 25, 20, 'W', 2)
    c.circle(20, 11, 2, 'O')
    c.outline()


@icon('ai.storyteller.filmcraft', ['filmcraft', 'filmcraft-bin', 'FilmCraft'], 'media', 'FilmCraft')
def filmcraft(c):
    # purple disc with a white horned owl
    c.circle(16, 16, 13, 'M')
    c.bevel(['M'])
    c.poly([(8, 5), (14, 9), (9, 11)], 'W')           # ear tufts
    c.poly([(24, 5), (18, 9), (23, 11)], 'W')
    c.ellipse(16, 20, 8, 9, 'W')                      # body / chest
    c.ellipse(16, 13, 8, 6, 'W')                      # head
    for y in (21, 24):
        c.hline(11, 21, y, 'w')
    c.circle(12, 13, 3, 'K'); c.circle(20, 13, 3, 'K')
    c.circle(12, 13, 1, 'Y'); c.circle(20, 13, 1, 'Y')
    c.poly([(15, 15), (17, 15), (16, 18)], 'O')       # beak
    c.outline()


@icon('fantasi', ['Fantasi'], 'audio', 'Fantasi')
def fantasi(c):
    # lilac equaliser bars riding a blue wave
    for i, (y0, y1) in enumerate(((7, 16), (4, 18), (8, 17), (3, 19), (5, 15), (9, 14))):
        x = 5 + i * 4
        c.rect(x, y0, x + 2, y1, 'm')
        c.vline(x + 2, y0, y1, 'M')
    c.line(5, 23, 10, 25, 'B', 3)
    c.line(10, 25, 16, 22, 'B', 3)
    c.line(16, 22, 22, 25, 'B', 3)
    c.line(22, 25, 27, 23, 'B', 3)
    c.outline()


@icon('flowtunes', ['Flowtunes'], 'audio', 'Flowtunes')
def flowtunes(c):
    # a mirrored waveform, lilac on the left fading to blue on the right
    hs = (5, 9, 15, 21, 25, 19, 13, 8, 4)
    for i, h in enumerate(hs):
        x = 3 + i * 3
        col = 'm' if i < 4 else ('b' if i > 4 else 'M')
        c.rect(x, 16 - h // 2, x + 1, 16 + h // 2, col)
    c.outline()


@icon('folio', ['Folio'], 'system', 'Folio')
def folio(c):
    # purple folder, a pale sheet peeking out, blue front flap
    c.rrect(3, 5, 28, 26, 'M', 2)
    c.rect(3, 5, 12, 8, 'M')
    c.bevel(['M'])
    c.rect(6, 9, 25, 18, 'W')
    c.hline(8, 20, 11, 'S'); c.hline(8, 16, 14, 'S')
    c.rrect(3, 16, 28, 28, 'B', 2)
    c.bevel(['B'])
    c.hline(7, 12, 22, '6')
    c.outline()


@icon('io.github.tsouth89.Omakade', ['omakade', 'Omakade'], 'games', 'Omakade')
def omakade(c):
    # dark green cabinet, a cream card holding a play button
    c.rrect(3, 3, 28, 28, '4', 5)
    c.bevel(['4'])
    c.rrect(7, 6, 24, 25, 'y', 2)
    c.rrect(12, 9, 19, 22, 'k', 2)
    c.tri((14, 12), (14, 19), (18, 15), 'C')
    c.outline()


@icon('omaview', ['Omaview', 'Media Viewer'], 'media', 'Media Viewer')
def omaview(c):
    # a lilac-framed picture with a play badge in the corner
    c.rect(3, 4, 25, 22, 'b')
    c.bevel(['b'])
    c.rect(5, 6, 23, 20, 'B')
    c.circle(10, 10, 2, 'm')
    c.poly([(5, 20), (11, 13), (16, 20)], 'k')
    c.poly([(11, 20), (17, 14), (23, 20)], 's')
    c.circle(22, 22, 7, 'K')
    c.circle(22, 22, 6, 'k')
    c.tri((20, 19), (20, 25), (25, 22), 'B')
    c.outline()


# ---- #12: Raiden-MeixElysia (Omarchy 4.6.1 agents, Plain, TuneD)

@icon('omarchy-agent', ['org.omarchy.agent', 'omarchy-agent-picker', 'Agent'], 'omarchy', 'Agent')
def omarchy_agent(c):
    # accent robot head: antenna, visor, two happy ^ ^ eyes
    c.vline(16, 3, 6, 'K')
    c.circle(16, 4, 1.5, 'a')
    c.rrect(5, 8, 26, 27, 'A', 6)
    c.bevel(['A'])
    c.rrect(8, 13, 23, 22, 'k', 3)
    for x in (10, 18):
        c.sprite(x, 16, """
            .##.
            #..#
        """, {'#': 'a'})
    c.rect(3, 15, 4, 20, 'A'); c.rect(27, 15, 28, 20, 'A')
    c.outline()


@icon('omarchy-agent-amp', ['org.omarchy.amp', 'amp-desktop', 'amp-desktop-bin', 'ampcode', 'amp-cli'], 'ai', 'Amp')
def amp(c):
    # blue tile carrying the lowercase "amp" wordmark
    c.rrect(3, 6, 28, 25, 'B', 4)
    c.bevel(['B'])
    c.sprite(6, 11, """
        WWWW..WWWWWWW..WWWW.
        ...WW.WW.WW.WW.WW..WW
        .WWWW.WW.WW.WW.WW..WW
        WW.WW.WW.WW.WW.WW..WW
        .WWWW.WW.WW.WW.WWWWW.
        ...............WW....
        ...............WW....
    """)
    c.outline()


@icon('omarchy-agent-commandcode', ['org.omarchy.commandcode', 'commandcode', 'command-code'], 'ai', 'Command Code')
def commandcode(c):
    # the ⌘ key glyph: four loops joined by a square
    for cx, cy in ((8.5, 8.5), (23.5, 8.5), (8.5, 23.5), (23.5, 23.5)):
        c.circle(cx, cy, 5.5, 'B')
        c.circle(cx, cy, 2, '.')
    c.rect(11, 11, 21, 21, 'B')
    c.rect(14, 14, 18, 18, '.')
    c.bevel(['B'])
    c.outline()


@icon('omarchy-agent-devin', ['org.omarchy.devin', 'devin', 'devin-cli', 'Devin'], 'ai', 'Devin')
def devin(c):
    # three linked blue hexagons around a pale knot
    def hexa(cx, cy, col):
        c.poly([(cx - 6, cy), (cx - 3, cy - 5), (cx + 3, cy - 5),
                (cx + 6, cy), (cx + 3, cy + 5), (cx - 3, cy + 5)], col)
    for cx, cy in ((19, 8), (9, 16), (19, 24)):
        hexa(cx, cy, 'B')
    c.bevel(['B'])
    for cx, cy in ((19, 8), (9, 16), (19, 24)):
        c.line(cx, cy, 15, 16, '6', 2)
    c.circle(15, 16, 2.5, 'b')
    c.outline()


@icon('omarchy-agent-omp', ['org.omarchy.omp', 'oh-my-pi', 'omp'], 'ai', 'Oh My Pi')
def oh_my_pi(c):
    # a bold blue π with a kicked-out right leg
    c.rect(3, 4, 28, 10, 'B')
    c.rect(7, 11, 12, 27, 'B')
    c.rect(19, 11, 24, 24, 'B')
    c.rect(21, 24, 28, 27, 'B')
    c.bevel(['B'])
    c.hline(4, 27, 4, 'b')
    c.outline()


@icon('plain', ['Plain', 'org.omarchy.plain', 'omarchy-launch-editor'], 'omarchy', 'Text Editor')
def plain(c):
    # a dark page of code lines, a lilac text cursor after the last one
    c.rrect(4, 3, 27, 28, 'k', 2)
    c.bevel(['k'])
    rows = ((7, 2, 4, 'S'), (11, 6, 10, 'B'), (15, 2, 7, 'B'), (19, 6, 9, 'S'))
    for y, x0, n, col in rows:
        c.rect(5 + x0, y, 5 + x0 + n, y + 1, col)
        c.rect(5 + x0 + n + 2, y, min(24, 5 + x0 + n + 7), y + 1, 'b' if col == 'B' else 'w')
    c.rect(7, 23, 12, 24, 'B')
    c.rect(15, 22, 15, 25, 'm')
    c.hline(14, 16, 22, 'm'); c.hline(14, 16, 25, 'm')
    c.outline()


@icon('tuned', ['tuned-gui', 'TuneD', 'com.redhat.tuned'], 'system', 'TuneD')
def tuned(c):
    # cyan stopwatch whose face holds a grey gear, a white wrench across it
    c.rect(13, 3, 19, 4, 'C')
    c.rect(15, 5, 17, 6, '5')
    c.line(23, 6, 25, 8, 'C', 2)
    c.circle(16, 17, 11, 'C')
    c.bevel(['C'])
    c.circle(16, 17, 8.5, 'k')
    c.rect(15, 10, 17, 24, 's')
    c.rect(9, 16, 23, 18, 's')
    for x, y in ((11, 12), (20, 12), (11, 21), (20, 21)):
        c.rect(x, y, x + 1, y + 1, 's')
    c.circle(16, 17, 5, 's')
    c.circle(16, 17, 2, 'k')
    c.line(8, 25, 19, 14, 'w', 2)
    c.circle(21, 12, 3, 'w')
    c.rect(22, 10, 24, 11, 'k')
    c.px(22, 12, 'k')
    c.outline()


@icon('system-reboot', ['system-restart', 'system-reboot-symbolic', 'view-refresh-system'], 'system', 'Reboot')
def system_reboot(c):
    # green disc with a white restart arrow curling round to the top
    c.circle(16, 16, 12.5, 'G')
    c.bevel(['G'])
    c.arc(16, 16, 8, 5.5, 300, 250, 'W')
    c.tri((17, 4), (17, 13), (23, 8), 'W')
    c.outline()


@icon('ai.lody.desktop', ['lodyDesktop', 'lody', 'Lody', 'lody-desktop'], 'ai', 'Lody')
def lody(c):
    # a tilted jellyfish: teal bell, blue underside, wavy tentacles trailing lower left
    def tentacle(pts, tip):
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            c.line(*a, *b, 'B' if i >= tip else 'c', 2)
    tentacle([(13, 14), (10, 17), (5, 18), (4, 21)], 2)
    tentacle([(17, 15), (14, 20), (10, 22), (9, 26)], 2)
    tentacle([(20, 16), (19, 21), (16, 24), (15, 27)], 2)
    tentacle([(24, 17), (23, 21), (25, 24), (22, 27)], 2)
    c.poly([(8, 13), (8, 10), (11, 6), (15, 4), (20, 4), (25, 7), (28, 12), (28, 17), (26, 19), (23, 18)], 'C')
    c.bevel(['C'])
    c.poly([(11, 13), (13, 10), (17, 8), (21, 10), (24, 14), (24, 17)], 'B')
    c.hline(16, 18, 9, 'b')
    c.pixels([(14, 10), (15, 10)], 'b')
    c.outline()


@icon('fyi.fortime.Fcitx5Osk', ['fcitx5-osk', 'fcitx5-osk-git'], 'system', 'Fcitx 5 Osk')
def fcitx5_osk(c):
    # a dark disc with a thin white rim, "OSK" over a white keyboard
    c.circle(16, 16, 13, 'W')
    c.circle(16, 16, 12, 'k')
    c.text(11, 7, 'OSK', 'W', font=3)
    c.rrect(8, 14, 24, 22, 'W', 1)
    for x in range(10, 23, 2):
        c.px(x, 16, 'k')
    for x in range(11, 22, 2):
        c.px(x, 18, 'k')
    c.hline(12, 20, 20, 'k')
    c.outline()
