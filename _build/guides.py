"""Long-form content for 12moon.games: TV Mirror device guides and articles.

Plain strings (not f-strings). build.py replaces these placeholders:
  %EMAIL%  contact address
  %PLAY%   TV Mirror on Google Play
"""

# ---------------------------------------------------------------- device guides
# path -> (title, meta description, body). The breadcrumb is added by build.py.

GUIDE_PAGES = {}

GUIDE_PAGES["/tv-mirror/iphone-ipad/"] = (
    "How to mirror an iPhone or iPad to Android TV or Google TV – TV Mirror guide",
    "Step-by-step: mirror your iPhone or iPad to an Android TV or Google TV with Screen Mirroring in Control Center. Where to find the button, sound, videos, presenting and fixes.",
    """
<h1>Mirror an iPhone or iPad to your TV</h1>
<p class="lead">You don't need an Apple TV, a cable or an extra app on your iPhone. With TV Mirror open on your Android TV or Google TV, the TV shows up in the iPhone's own Screen Mirroring menu, just like an Apple TV would.</p>

<h2>What you need</h2>
<ul>
<li>An <strong>iPhone or iPad</strong> with <em>Screen Mirroring</em> in Control Center. Every iPhone and iPad from the last ten years has it.</li>
<li>An <strong>Android TV or Google TV</strong> (Android 8.0 or newer) with <a href="%PLAY%">TV Mirror</a> installed. Not sure what your TV runs? See <a href="/guides/is-my-tv-an-android-tv/">how to check if your TV is an Android TV or Google TV</a>.</li>
<li>Both devices on the <strong>same Wi-Fi network</strong>. A guest network usually won't work, because guest networks stop devices from seeing each other.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>On the TV, open <strong>TV Mirror</strong> and leave it on its home screen. The top of the screen says <em>Ready to mirror</em> and shows the name your TV uses on the network.</li>
<li>On the iPhone or iPad, open <strong>Control Center</strong> (see <a href="#control-center">where to find it</a> below).</li>
<li>Tap <strong>Screen Mirroring</strong>, the button with two overlapping rectangles.</li>
<li>Pick your TV. It appears with its name followed by <em>(TV Mirror)</em>, for example <code>Living Room (TV Mirror)</code>.</li>
<li>After a few seconds your screen appears on the TV. Everything you do on the phone now shows on the big screen.</li>
</ol>

<h2 id="control-center">Where is Control Center?</h2>
<div class="table"><table>
<tr><th>Device</th><th>How to open Control Center</th></tr>
<tr><td>iPhone with Face ID (iPhone X and newer)</td><td>Swipe down from the <strong>top-right corner</strong>, where the battery icon is.</td></tr>
<tr><td>iPhone with a Home button (iPhone SE, 8 and older)</td><td>Swipe up from the <strong>bottom edge</strong> of the screen.</td></tr>
<tr><td>iPad</td><td>Swipe down from the <strong>top-right corner</strong>.</td></tr>
</table></div>
<p><strong>Screen Mirroring button missing?</strong> Since iOS 18, Control Center can be rearranged and buttons can be removed. Touch and hold an empty area of Control Center, tap <em>Add a Control</em>, search for <em>Screen Mirroring</em> and add it back.</p>

<h2>Watching videos and photos</h2>
<p>Turn the phone sideways and switch the video to full screen. The picture then fills the TV. In portrait, the TV shows your screen in the middle with dark bars on both sides. That is normal: TV Mirror keeps the shape of your screen and never stretches it.</p>
<p>The <strong>Photos</strong> app works especially well. Open an album, tap a photo, then swipe through the pictures while the whole room watches. Videos you filmed yourself play with sound on the TV. Our guide to <a href="/guides/show-phone-photos-on-tv/">showing phone photos and videos on the TV</a> has more ideas.</p>
<p>Some apps show their own AirPlay button inside the video player. TV Mirror is built around <em>Screen Mirroring</em>, so if an app's own button doesn't behave as you expect, start Screen Mirroring from Control Center instead and play the video full screen.</p>

<h2>Sound</h2>
<p>While you mirror, sound plays through the TV instead of the phone's speaker. Use the <strong>TV remote</strong> to change the volume. If you hear nothing, check that the phone isn't on silent with the app muted, that the TV isn't muted, and that the app you're using really plays sound.</p>

<h2>Presenting from an iPhone or iPad</h2>
<ul>
<li><strong>Turn on a Focus mode</strong> (for example <em>Do Not Disturb</em>) before you start. Notifications are mirrored too, and nobody needs to see your messages on the big screen.</li>
<li><strong>Stop the screen from locking.</strong> If the phone locks during a long presentation or film, the mirror stops showing your content. Go to <em>Settings › Display &amp; Brightness › Auto-Lock</em> and choose a longer time or <em>Never</em> while you present.</li>
<li><strong>Plug in the charger</strong> for long sessions. Mirroring keeps the screen, Wi-Fi and video encoder busy, which uses more battery than usual.</li>
</ul>

<h2>Movies and series show a black screen</h2>
<p>Many streaming services block screen mirroring to protect their films. The rest of the screen mirrors normally, but the video stays black or the app refuses to play. This is decided by the streaming service, not by TV Mirror, and no mirroring app can get around it. The easy fix is to install that service's app on your TV. Read more in <a href="/guides/black-screen-when-mirroring/">why movies turn black when you mirror</a>.</p>

<h2>Stop mirroring</h2>
<p>Open Control Center, tap <strong>Screen Mirroring</strong> and then <strong>Stop Mirroring</strong>. Closing TV Mirror on the TV also ends the session. TV Mirror doesn't run in the background, so once it is closed your TV disappears from the list until you open it again.</p>

<h2>Quick fixes</h2>
<ul>
<li><strong>The TV isn't in the list:</strong> make sure TV Mirror is open on the TV, check the Wi-Fi name on both devices, and pause any VPN on the phone.</li>
<li><strong>The picture stutters:</strong> move closer to the router or use 5 GHz Wi-Fi. See <a href="/guides/screen-mirroring-lag-wifi-tips/">why screen mirroring lags and how to fix it</a>.</li>
<li><strong>It connects and then drops:</strong> turn Wi-Fi off and on again on the phone, then reopen TV Mirror.</li>
</ul>
<div class="note">Still stuck? The <a href="/tv-mirror/troubleshooting/">troubleshooting page</a> goes through every common problem one by one.</div>
""")

GUIDE_PAGES["/tv-mirror/mac/"] = (
    "How to mirror a Mac to Android TV or Google TV – TV Mirror guide",
    "Mirror a MacBook, iMac or Mac mini to an Android TV or Google TV with macOS Screen Mirroring, or use the TV as a second display. Steps, sound, resolution and presenting tips.",
    """
<h1>Mirror a Mac to your TV</h1>
<p class="lead">MacBook, iMac or Mac mini: macOS can already send its screen to a TV with the built-in Screen Mirroring feature. Open TV Mirror on your Android TV or Google TV and the TV appears in that menu.</p>

<h2>What you need</h2>
<ul>
<li>A Mac with <em>Screen Mirroring</em> in Control Center or the menu bar.</li>
<li>An Android TV or Google TV with <a href="%PLAY%">TV Mirror</a> open on the screen.</li>
<li>The Mac and the TV on the <strong>same Wi-Fi network</strong>. A Mac connected by cable to the same router works too.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>Open <strong>TV Mirror</strong> on the TV and keep it on its home screen.</li>
<li>On the Mac, click <strong>Control Center</strong> in the menu bar at the top right (the icon with two switches).</li>
<li>Click <strong>Screen Mirroring</strong>.</li>
<li>Select your TV, shown as <em>TV name (TV Mirror)</em>.</li>
<li>Choose how to use the TV (see below). After a moment the picture appears on the TV.</li>
</ol>
<p>Tip: if you mirror often, open <em>System Settings › Control Center</em> and set <em>Screen Mirroring</em> to <em>Always Show in Menu Bar</em>. Then it is one click away.</p>

<h2>Mirror or extend?</h2>
<p>macOS offers two ways to use the TV, and choosing the right one makes a big difference:</p>
<div class="table"><table>
<tr><th>Option</th><th>What the TV shows</th><th>Best for</th></tr>
<tr><td><strong>Mirror Built-in Display</strong></td><td>Exactly what is on your Mac screen</td><td>Showing something to people in the room, quick demos, photos</td></tr>
<tr><td><strong>Use As Separate Display</strong></td><td>An extra desktop next to your Mac screen</td><td>Presentations with speaker notes, keeping a video on the TV while you work</td></tr>
</table></div>
<p>With a separate display you drag windows across to the TV like a second monitor. To decide on which side of your Mac screen the TV "sits", open <em>System Settings › Displays</em>, click <em>Arrange</em> and drag the TV's rectangle to the left or right.</p>

<h2>Sharper text and the right size</h2>
<p>The TV shows your Mac at up to 1080p. If text looks too small or a little soft, open <em>System Settings › Displays</em>, select the TV and choose a resolution such as 1920 × 1080, or a larger "looks like" size so that text is readable from the sofa. In mirror mode, macOS has to fit one picture to two screens with different shapes, so you may see thin bars at the edges. That is expected.</p>

<h2>Sound</h2>
<p>Sound normally switches to the TV when mirroring starts. If it keeps coming from the Mac, open <em>System Settings › Sound › Output</em> and pick the TV. Switch back to the Mac's speakers there when you are done.</p>

<h2>Presenting from a Mac</h2>
<ul>
<li>Use <strong>Use As Separate Display</strong>. Keynote, PowerPoint and Google Slides can then show the slides on the TV and your notes and next slide on the Mac.</li>
<li>Turn on <strong>Do Not Disturb</strong> so that notifications don't pop up on the TV.</li>
<li>Close private windows and tabs before you start, especially in mirror mode.</li>
<li>Connect the Mac to power. Long mirroring sessions use more battery.</li>
</ul>

<h2>Stop mirroring</h2>
<p>Open Control Center › Screen Mirroring and click your TV again to disconnect, or simply close TV Mirror on the TV.</p>

<h2>Quick fixes</h2>
<ul>
<li><strong>The TV isn't listed:</strong> check that TV Mirror is open, that the Mac and TV use the same network, and turn off any VPN for a moment.</li>
<li><strong>Screen Mirroring is greyed out:</strong> some work Macs managed by a company switch the feature off. Only the IT department can turn it back on.</li>
<li><strong>Choppy picture:</strong> see <a href="/guides/screen-mirroring-lag-wifi-tips/">our Wi-Fi tips for smooth mirroring</a>.</li>
</ul>
<div class="note">More help: <a href="/tv-mirror/troubleshooting/">troubleshooting</a> · <a href="/tv-mirror/faq/">FAQ</a></div>
""")

GUIDE_PAGES["/tv-mirror/windows/"] = (
    "How to mirror a Windows PC to Android TV from Chrome or Edge – TV Mirror guide",
    "Mirror a Windows 10 or 11 laptop or PC to an Android TV or Google TV from Chrome or Edge with TV Mirror. No software to install. Tab, window or full screen, sound, and the certificate warning explained.",
    """
<h1>Mirror a Windows PC to your TV</h1>
<p class="lead">No download, no driver, no account. TV Mirror runs a small web page on your TV, and your PC opens it in Chrome or Edge over Wi-Fi. Your browser does the rest.</p>

<h2>Why not the Windows "Cast" or Win + K button?</h2>
<p>The <em>Cast</em> or <em>Project</em> button built into Windows uses a technology called Miracast. Most Android TV and Google TV devices don't include a Miracast receiver, so the TV never appears there. TV Mirror uses your browser instead, which works on any Windows 10 or 11 PC. (Curious about the differences? See <a href="/guides/airplay-vs-google-cast-vs-miracast/">AirPlay, Google Cast and Miracast explained</a>.)</p>

<h2>What you need</h2>
<ul>
<li><strong>Google Chrome</strong> or <strong>Microsoft Edge</strong>, updated to the latest version.</li>
<li>The PC and the TV on the <strong>same network</strong>. Wi-Fi or a cable to the same router both work.</li>
<li><a href="%PLAY%">TV Mirror</a> open on the TV. Its Windows card shows an address such as <code>192.168.1.20:9443</code>. Yours will be different.</li>
</ul>

<h2>Step by step</h2>
<ol class="steps">
<li>In Chrome or Edge, type the address shown on the TV into the address bar exactly as shown, including <code>:9443</code>, and press Enter. You don't need to type <code>https://</code>.</li>
<li>The first time, the browser shows a privacy or certificate warning. Click <strong>Advanced</strong> and then <strong>Proceed</strong> (Chrome) or <strong>Continue</strong> (Edge). <a href="#certificate">Why does this appear?</a></li>
<li>The TV Mirror page opens. Click <strong>Share screen</strong>.</li>
<li>The browser asks what to share. Choose a tab, a window or your entire screen (see the table below), switch on sound if you want it, and click <strong>Share</strong>.</li>
<li>Your screen appears on the TV. To stop, click <strong>Stop sharing</strong> in the bar at the bottom of the screen, or close the TV Mirror tab.</li>
</ol>

<h2>Tab, window or entire screen?</h2>
<div class="table"><table>
<tr><th>Choice</th><th>What the TV shows</th><th>Sound</th></tr>
<tr><td><strong>Chrome/Edge tab</strong></td><td>Only that one browser tab, even if you switch to other windows</td><td>Yes, tick <em>Also share tab audio</em></td></tr>
<tr><td><strong>Window</strong></td><td>One program window</td><td>No: browsers can't capture sound from a single window</td></tr>
<tr><td><strong>Entire screen</strong></td><td>Everything on your monitor</td><td>Yes, tick <em>Also share system audio</em></td></tr>
</table></div>
<p>For a film or a YouTube video in the browser, sharing just that <strong>tab</strong> gives the cleanest result: you can keep using the rest of your PC privately while the TV plays. For games, desktop apps and slide shows, share the <strong>entire screen</strong>.</p>

<h2 id="certificate">About the certificate warning</h2>
<p>Browsers only allow screen sharing on secure (HTTPS) pages. A website on the internet gets its security certificate from a public authority. Your TV, however, is a device in your own home with a private address like 192.168.x.x, and no public authority can certify that. TV Mirror therefore creates its own certificate on the TV, and the browser warns you because it doesn't recognise who issued it.</p>
<p>The connection is still encrypted and stays inside your home network. You only need to accept the warning once per browser. If you ever see this warning for an address that is <em>not</em> the one shown on your TV, don't continue.</p>

<h2>Getting a smooth picture</h2>
<ul>
<li><strong>Hardware encoding:</strong> TV Mirror asks your browser to use the PC's video encoder and sends up to 60 frames per second at up to 1080p.</li>
<li><strong>Plug in your laptop.</strong> On battery, Windows power saving can slow the processor and the encoder down.</li>
<li><strong>Use 5 GHz Wi-Fi or a cable.</strong> A PC connected to the router with a cable is the most reliable setup of all.</li>
<li><strong>Close heavy downloads</strong> and other streams while you mirror.</li>
</ul>
<p>More on this in <a href="/guides/screen-mirroring-lag-wifi-tips/">why screen mirroring lags and how to fix it</a>.</p>

<h2>Save the address for next time</h2>
<p>Once the page has opened, bookmark it. The TV keeps the same address as long as your router gives it the same one. After a router restart the address can change; TV Mirror always shows the current one on the TV. If you want it to stay fixed, most routers let you "reserve" an address for a device in their settings (often called <em>DHCP reservation</em> or <em>static lease</em>).</p>

<h2>Presenting from a Windows laptop</h2>
<ul>
<li>Start the slide show in PowerPoint and share the <strong>entire screen</strong>.</li>
<li>Turn on <em>Do not disturb</em> in Windows notifications so that pop-ups don't appear on the TV.</li>
<li>Test the setup a few minutes before people arrive, including sound.</li>
</ul>

<h2>Quick fixes</h2>
<ul>
<li><strong>The page doesn't open:</strong> check the address and the <code>:9443</code> part, make sure both devices are on the same network, and use the address currently shown on the TV.</li>
<li><strong>No sound:</strong> share a tab with <em>tab audio</em> or the entire screen with <em>system audio</em>. A single window never includes sound.</li>
<li><strong>Black area instead of a film:</strong> copy-protected video can't be shared. See <a href="/guides/black-screen-when-mirroring/">why movies turn black when you mirror</a>.</li>
</ul>
<div class="note">More help: <a href="/tv-mirror/troubleshooting/">troubleshooting</a> · <a href="/tv-mirror/faq/">FAQ</a></div>
""")

GUIDE_PAGES["/tv-mirror/android/"] = (
    "How to mirror an Android phone to Android TV or Google TV – TV Mirror guide",
    "Mirror an Android phone or tablet to an Android TV or Google TV with the built-in Cast / Screen Cast button or the Google Home app. Brand names, casting vs mirroring, and fixes.",
    """
<h1>Mirror an Android phone or tablet to your TV</h1>
<p class="lead">Good news for Android users: Android TV and Google TV already include a Google Cast receiver. Your phone can mirror its screen to it with a button that is already on the phone, and TV Mirror's home screen shows you how.</p>

<h2>Step by step</h2>
<ol class="steps">
<li>Connect the phone and the TV to the <strong>same Wi-Fi network</strong>.</li>
<li>Swipe down from the top of the screen twice to open <strong>Quick Settings</strong>.</li>
<li>Tap <strong>Screen Cast</strong> or <strong>Cast</strong> (the name depends on the brand, see below).</li>
<li>Choose your TV from the list and confirm with <strong>Start now</strong>.</li>
<li>Your screen appears on the TV. To stop, open Quick Settings again and tap the Cast tile, or tap <em>Disconnect</em> in the notification.</li>
</ol>
<p>Don't see the button? Tap the pencil (edit) icon in Quick Settings and drag the Cast tile into the visible area.</p>

<h2>What is the button called on my phone?</h2>
<div class="table"><table>
<tr><th>Brand</th><th>Look for</th></tr>
<tr><td>Google Pixel</td><td><strong>Screen Cast</strong> in Quick Settings</td></tr>
<tr><td>Samsung Galaxy</td><td><strong>Smart View</strong>. If your TV isn't listed there, use the Google Home app (below).</td></tr>
<tr><td>Xiaomi, Redmi, POCO</td><td><strong>Cast</strong> or <strong>Screen Cast</strong>, sometimes under <em>Connection &amp; sharing</em> in Settings</td></tr>
<tr><td>OnePlus, OPPO, realme</td><td><strong>Screen Cast</strong></td></tr>
<tr><td>Motorola, Nokia, Sony</td><td><strong>Cast</strong> or <strong>Screen Cast</strong></td></tr>
</table></div>

<h2>Works every time: the Google Home app</h2>
<p>If the Quick Settings button is missing or your TV doesn't appear there, the free Google Home app can always start screen casting:</p>
<ol class="steps">
<li>Install or open <strong>Google Home</strong> on your phone.</li>
<li>Select your TV, or add it if it isn't listed yet.</li>
<li>Tap <strong>Cast my screen</strong> and confirm.</li>
</ol>

<h2>Casting an app vs. mirroring the whole screen</h2>
<p>There are two ways to get something from an Android phone onto the TV, and it helps to know the difference:</p>
<ul>
<li><strong>Casting from an app</strong> (the Cast icon inside YouTube and many other video apps): the TV fetches the video from the internet itself, in full quality. Your phone is just the remote, so you can lock it or use other apps and the battery lasts much longer.</li>
<li><strong>Mirroring the screen</strong> (Screen Cast or Google Home): the TV shows exactly what is on your phone, whatever app it is. Use this for photos, apps without a Cast button, presentations and showing someone how to do something.</li>
</ul>
<p>Rule of thumb: for films and videos, use the app's own Cast button if it has one. For everything else, mirror the screen.</p>

<h2>Good to know</h2>
<ul>
<li>Android mirroring is handled by Google Cast on your TV, not by TV Mirror itself. Picture quality and delay therefore depend on Google Cast and your Wi-Fi.</li>
<li>Phones without Google services (some newer Huawei and Honor models) can't use Google Cast. Their <em>Wireless Projection</em> feature uses a different technology that most Android TVs don't support.</li>
<li>Turn on <em>Do Not Disturb</em> before showing your screen to others, because notifications are mirrored too.</li>
</ul>

<h2>Quick fixes</h2>
<ul>
<li><strong>The TV doesn't appear:</strong> check both devices are on the same Wi-Fi (not a guest network), switch Wi-Fi off and on again on the phone, and pause any VPN.</li>
<li><strong>Choppy picture:</strong> see <a href="/guides/screen-mirroring-lag-wifi-tips/">our Wi-Fi tips for smooth mirroring</a>.</li>
<li><strong>A film shows a black screen:</strong> streaming apps block mirroring; use their Cast button instead. More in <a href="/guides/black-screen-when-mirroring/">why movies turn black when you mirror</a>.</li>
</ul>
<div class="note">Have an iPhone, Mac or Windows PC too? TV Mirror lets those mirror to the same TV: <a href="/tv-mirror/iphone-ipad/">iPhone &amp; iPad</a> · <a href="/tv-mirror/mac/">Mac</a> · <a href="/tv-mirror/windows/">Windows</a></div>
""")

GUIDE_PAGES["/tv-mirror/troubleshooting/"] = (
    "TV Mirror troubleshooting – TV not showing, no sound, black screen, stutter",
    "Fix common screen mirroring problems with TV Mirror on Android TV and Google TV: TV not in the list, Windows page not opening, no sound, black screen, stuttering, delay and disconnects.",
    """
<h1>Troubleshooting</h1>
<p class="lead">Most mirroring problems come down to three things: the app isn't open on the TV, the devices aren't on the same network, or the network blocks devices from finding each other. Start with the problem you see and work from the top.</p>

<div class="links">
<a class="lbox" href="#not-listed"><span>TV isn't in the list<small>iPhone, iPad, Mac</small></span></a>
<a class="lbox" href="#windows"><span>Windows page won't open<small>Chrome, Edge</small></span></a>
<a class="lbox" href="#sound"><span>No sound<small>All devices</small></span></a>
<a class="lbox" href="#black"><span>Black picture<small>Films and series</small></span></a>
<a class="lbox" href="#stutter"><span>Stutter or freezes<small>Wi-Fi</small></span></a>
<a class="lbox" href="#drops"><span>Connection drops<small>Disconnects</small></span></a>
</div>

<h2 id="not-listed">My TV doesn't appear in the list</h2>
<ol class="steps">
<li><strong>Is TV Mirror open on the TV?</strong> TV Mirror only receives while it is open and on screen. If you pressed Home or another app opened, start TV Mirror again and wait until it says <em>Ready to mirror</em>.</li>
<li><strong>Same network?</strong> Check the Wi-Fi name on both devices. Phones sometimes jump to mobile data or a neighbour's network. Dual-band routers are fine: a phone on 5 GHz and a TV on 2.4 GHz from the same router can see each other.</li>
<li><strong>Guest network or "client isolation"?</strong> Guest Wi-Fi and many office, hotel and student-housing networks stop devices from talking to each other. Use your main home network, or turn off <em>AP isolation</em> / <em>client isolation</em> in the router settings.</li>
<li><strong>VPN or "private relay"?</strong> Some VPN apps block local network traffic. Pause the VPN and try again.</li>
<li><strong>Restart the basics.</strong> Switch Wi-Fi off and on on the phone, close and reopen TV Mirror, and if needed restart the router.</li>
</ol>
<p><strong>Mesh Wi-Fi and advanced routers:</strong> iPhones and Macs find nearby screens through small "announcement" messages (multicast / mDNS). Some mesh systems and routers filter them. If your TV still doesn't appear, look in the router settings for <em>multicast</em>, <em>mDNS</em>, <em>Bonjour</em> or <em>IGMP snooping</em> and try changing that setting, or connect both devices to the same mesh point. Our <a href="/guides/screen-mirroring-lag-wifi-tips/">Wi-Fi guide</a> explains this in more detail.</p>

<h2 id="windows">The Windows page doesn't open</h2>
<ul>
<li>Type the address exactly as shown on the TV, including the number after the colon (<code>:9443</code>).</li>
<li>Use Chrome or Edge. Other browsers may not support the screen-sharing features TV Mirror needs.</li>
<li>If Windows asks whether this network is public or private, choose <em>Private network</em>. Some security programs block connections to devices at home, so try pausing them briefly.</li>
<li>The TV's address can change after a router restart. Always use the one currently shown on the TV.</li>
<li>Seeing the certificate warning every time? That happens when you use a different browser or the TV's address changed. Accepting it once per address and browser is enough. <a href="/tv-mirror/windows/#certificate">Why the warning appears</a>.</li>
</ul>

<h2 id="sound">There is no sound</h2>
<ul>
<li><strong>Windows:</strong> share a <em>tab</em> with <em>Also share tab audio</em>, or the <em>Entire screen</em> with <em>Also share system audio</em>. Sharing a single window never includes sound.</li>
<li><strong>iPhone/iPad:</strong> check that the app you're using actually plays sound and isn't muted inside the app.</li>
<li><strong>Mac:</strong> open <em>System Settings › Sound › Output</em> and choose the TV.</li>
<li><strong>TV:</strong> check the TV volume and that it isn't muted or set to an external speaker or soundbar that is switched off.</li>
</ul>

<h2 id="black">The picture is black</h2>
<p>Apps and websites that play copy-protected video (most movie and series services) block screen capture. You'll see a black area or an error while everything else mirrors normally. This protection is enforced by the app or website, so no mirroring app can show that content. Use the service's app on your TV or the app's own Cast button instead. Full explanation: <a href="/guides/black-screen-when-mirroring/">why movies turn black when you mirror</a>.</p>
<p>If <em>everything</em> is black, including the home screen, stop mirroring, close TV Mirror, open it again and reconnect.</p>

<h2 id="stutter">The picture stutters or freezes</h2>
<ul>
<li>Move the router, the TV or the phone closer, or remove obstacles between them. Walls, floors and metal furniture weaken Wi-Fi a lot.</li>
<li>Prefer 5 GHz Wi-Fi, and connect the TV with an Ethernet cable if it has a port.</li>
<li>Large downloads, cloud backups and other video streams on the same network compete for bandwidth.</li>
<li>On a laptop, plug in the charger so that power saving doesn't slow the video encoder.</li>
</ul>
<p>Step-by-step Wi-Fi advice: <a href="/guides/screen-mirroring-lag-wifi-tips/">why screen mirroring lags and how to fix it</a>.</p>

<h2>The picture is blurry or small</h2>
<ul>
<li><strong>Bars at the sides:</strong> a phone held upright is tall and narrow, so the TV shows it in the middle. Turn the phone sideways and use full screen for videos.</li>
<li><strong>Soft text from a Mac:</strong> choose a resolution like 1920 × 1080 for the TV in <em>System Settings › Displays</em>.</li>
<li><strong>Quality drops for a moment:</strong> the sending device lowers quality automatically when Wi-Fi gets weaker. It recovers when the signal improves.</li>
</ul>

<h2 id="drops">The connection drops after a while</h2>
<ul>
<li><strong>The phone locked.</strong> When an iPhone or Android phone locks its screen, mirroring stops showing your content. Set a longer auto-lock time while mirroring.</li>
<li><strong>TV Mirror was closed.</strong> If another app or the TV's screensaver took over, open TV Mirror again.</li>
<li><strong>Weak Wi-Fi.</strong> At the edge of the Wi-Fi range, connections drop. Move closer to the router or use a cable for the TV.</li>
</ul>

<h2>There is a short delay</h2>
<p>That is intentional. TV Mirror keeps a small buffer, usually well under a second, so that short Wi-Fi hiccups don't turn into stutters. For video, photos and presentations this gives a much smoother result. Fast action games are better played on a wired connection or directly on the TV.</p>

<h2>About ads</h2>
<p>The free version may show a short ad when TV Mirror opens. Ads are never shown while you are mirroring. A one-time purchase in the app removes them.</p>

<h2>Still stuck?</h2>
<p>Write to us at <a href="mailto:%EMAIL%">%EMAIL%</a>. Tell us your TV model, what you're mirroring from (for example iPhone 15, MacBook Air, Windows 11 with Chrome) and what you see, and we'll help.</p>
""")

# ---------------------------------------------------------------- articles
# Shown in /guides/ newest first. date = ISO date, shown as "2 December 2026".

ARTICLES = []

ARTICLES.append(dict(
    slug="screen-mirroring-lag-wifi-tips",
    date="2026-12-02",
    title="Why does screen mirroring lag? Wi-Fi tips for smooth mirroring to your TV",
    h1="Why does screen mirroring lag, and how do you fix it?",
    desc="Why screen mirroring stutters or lags on Wi-Fi, and practical fixes: 2.4 vs 5 GHz, router placement, mesh systems, cables, busy networks and realistic expectations.",
    summary="Stutter, freezes and delay explained, with fixes for your Wi-Fi and router.",
    body="""
<p class="lead">Mirroring a phone or laptop to a TV looks simple: the picture just appears on the big screen. Behind it, your device has to capture, compress, send and play back up to sixty pictures every second over Wi-Fi. When something on that path slows down, you see stutter, freezes or a picture that runs behind. Here is what is going on, and what actually helps.</p>

<h2>What happens when you mirror</h2>
<p>Every mirroring technology, whether AirPlay, Google Cast or a browser, follows the same five steps:</p>
<ol class="steps">
<li><strong>Capture:</strong> the phone or computer takes a picture of its own screen, many times a second.</li>
<li><strong>Encode:</strong> a video chip compresses each picture into a video stream, because raw pictures would be far too big to send.</li>
<li><strong>Send:</strong> the stream travels over your Wi-Fi to the router and from the router to the TV.</li>
<li><strong>Decode:</strong> the TV's video chip unpacks the stream.</li>
<li><strong>Display:</strong> the TV shows each picture at the right moment, together with the sound.</li>
</ol>
<p>Steps 1, 2, 4 and 5 are done by dedicated chips and are very predictable. Step 3, the Wi-Fi, is not. Wi-Fi shares the air with your neighbours, your other devices and sometimes the microwave. A packet that takes 5 milliseconds one moment can take 80 the next. That unevenness, called <em>jitter</em>, is the main cause of stutter.</p>

<h2>Delay versus stutter: a trade-off</h2>
<p>A receiver can deal with jitter in two ways. It can show every picture the instant it arrives, which keeps the delay tiny but makes the picture jerk whenever Wi-Fi hiccups. Or it can keep a small reserve of pictures, a <em>buffer</em>, and play them at an even pace, which adds a little delay but rides out short hiccups smoothly.</p>
<p>TV Mirror deliberately chooses smoothness: it keeps a buffer of well under a second. For films, photos, presentations and most apps you won't notice the delay, but you will notice that the picture doesn't jerk. For fast action games, where every millisecond counts, no Wi-Fi mirroring is ideal; there a cable or playing directly on the TV works better.</p>

<h2>Fix 1: use 5 GHz instead of 2.4 GHz</h2>
<p>Most routers send two Wi-Fi bands. The 2.4 GHz band reaches further but is slow and crowded: every neighbour's router, Bluetooth device and many household gadgets use it. The 5 GHz band is much faster and less crowded, but its range is shorter and walls weaken it more.</p>
<ul>
<li>If your router shows two network names (for example <code>Home</code> and <code>Home-5G</code>), connect both the TV and the phone or laptop to the 5 GHz one.</li>
<li>If it shows one name for both bands, the router picks the band itself. Being closer to the router usually means you get 5 GHz.</li>
<li>The two devices don't have to be on the same band to find each other, as long as they are on the same router. But for mirroring, 5 GHz on both sides gives the best result.</li>
</ul>

<h2>Fix 2: give the TV a cable</h2>
<p>If your TV or streaming box has an Ethernet port, plug it into the router with a cable. That removes half of the Wi-Fi path at once: the stream then only travels wirelessly from your phone to the router. This is the single most effective change for a smooth picture, especially in larger homes.</p>

<h2>Fix 3: think about where the router is</h2>
<ul>
<li>Wi-Fi spreads out from the router like light from a lamp. A router hidden in a cupboard, behind the TV or on the floor in a corner loses a lot of signal.</li>
<li>Thick walls, floors, mirrors, aquariums and metal cabinets block Wi-Fi. Each wall between the router and the TV costs range.</li>
<li>Try mirroring in the room where the router is. If it is smooth there and stutters elsewhere, distance is your problem.</li>
</ul>

<h2>Fix 4: keep the network quiet while you mirror</h2>
<p>Mirroring needs a steady stream. Large downloads, game updates, cloud photo backups and someone else watching 4K video at the same time all compete for the same air. If the picture stutters only at certain times of day, look for these. Pausing a big download for the duration of a film often makes the difference.</p>

<h2>Fix 5: mesh systems and repeaters</h2>
<p>Mesh Wi-Fi systems and repeaters extend coverage by passing traffic between several boxes. That is great for browsing, but every extra wireless hop adds delay and jitter. If your phone is connected to one mesh point and the TV to another, the stream may travel through both. Where possible, connect the TV's mesh point to the main router with a cable (often called <em>wired backhaul</em>).</p>
<p>Some mesh systems also filter the small announcement messages that iPhones and Macs use to find screens (multicast or mDNS). If your TV doesn't appear at all, rather than stuttering, look in the mesh app for settings called <em>multicast</em>, <em>mDNS</em>, <em>Bonjour</em> or <em>IGMP snooping</em>.</p>

<h2>Fix 6: help the sending device</h2>
<ul>
<li><strong>Laptops:</strong> plug in the charger. On battery, power saving can slow down the video encoder.</li>
<li><strong>Phones:</strong> close apps you aren't using and turn off Low Power Mode or Battery Saver while mirroring.</li>
<li><strong>Windows:</strong> when mirroring a browser video, share just that tab rather than the whole screen. There is less to encode, so the result is smoother.</li>
</ul>

<h2>Fix 7: restart the chain</h2>
<p>Routers that have been running for months sometimes become sluggish. If mirroring used to be smooth and suddenly isn't, restart the router, the TV and the phone. It sounds too simple, but it fixes a surprising number of problems.</p>

<h2>What is "normal"?</h2>
<div class="table"><table>
<tr><th>What you see</th><th>Normal?</th><th>What to do</th></tr>
<tr><td>A short delay (under a second) between phone and TV</td><td>Yes</td><td>Nothing. It keeps playback smooth.</td></tr>
<tr><td>Picture briefly gets softer, then sharp again</td><td>Yes</td><td>The sender lowers quality when Wi-Fi weakens. Improve the signal if it happens often.</td></tr>
<tr><td>Regular freezes or jerks every few seconds</td><td>No</td><td>Try 5 GHz, move closer, or use a cable for the TV.</td></tr>
<tr><td>Picture freezes and the connection drops</td><td>No</td><td>Weak signal or a sleeping device. See <a href="/tv-mirror/troubleshooting/#drops">connection drops</a>.</td></tr>
</table></div>

<h2>In short</h2>
<p>Mirroring is only as smooth as the Wi-Fi under it. Use 5 GHz, keep the router in the open, give the TV a cable if you can, and keep the network quiet during a film. With those basics in place, mirroring from an iPhone, Mac, Windows PC or Android phone to an Android TV runs smoothly in almost any home.</p>
<p>Using TV Mirror? Our device guides walk you through each step: <a href="/tv-mirror/iphone-ipad/">iPhone &amp; iPad</a>, <a href="/tv-mirror/mac/">Mac</a>, <a href="/tv-mirror/windows/">Windows</a> and <a href="/tv-mirror/android/">Android</a>.</p>
"""))

ARTICLES.append(dict(
    slug="airplay-vs-google-cast-vs-miracast",
    date="2026-12-02",
    title="AirPlay vs Google Cast vs Miracast: which screen mirroring works with your TV?",
    h1="AirPlay, Google Cast and Miracast: what's the difference?",
    desc="AirPlay, Google Cast (Chromecast) and Miracast explained in plain language: which devices use which, why your TV may not show up, and how to mirror any device to an Android TV.",
    summary="The three mirroring technologies in plain language, and which device uses which.",
    body="""
<p class="lead">"Cast", "Screen Mirroring", "Smart View", "Project", "AirPlay"... Every company gives its mirroring button a different name, and they don't all work with every TV. Behind those buttons there are really only three technologies. Once you know which one your device uses, it's easy to understand why a TV does or doesn't appear in the list.</p>

<h2>The short version</h2>
<div class="table"><table>
<tr><th></th><th>AirPlay</th><th>Google Cast</th><th>Miracast</th></tr>
<tr><td><strong>Made by</strong></td><td>Apple</td><td>Google</td><td>Wi-Fi Alliance (an industry standard)</td></tr>
<tr><td><strong>Used by</strong></td><td>iPhone, iPad, Mac</td><td>Android phones, Chrome browser, many apps</td><td>Windows (Win + K, "Cast"), older Android phones</td></tr>
<tr><td><strong>Button name</strong></td><td>Screen Mirroring, AirPlay</td><td>Cast, Screen Cast, Smart View*</td><td>Cast, Project, Connect, Wireless display</td></tr>
<tr><td><strong>Needs a router?</strong></td><td>Yes, same network</td><td>Yes, same network</td><td>No, direct connection</td></tr>
<tr><td><strong>Built into</strong></td><td>Apple TV, some Samsung, LG, Sony, Vizio TVs</td><td>Chromecast, Android TV, Google TV</td><td>Some TVs and dongles</td></tr>
</table></div>
<p class="muted">* Samsung's Smart View can use more than one technology depending on the TV.</p>

<h2>AirPlay: Apple's way</h2>
<p>AirPlay is how iPhones, iPads and Macs send their screen or a video to a TV. It works over your home network: the Apple device and the TV both connect to the same router, and the TV announces itself on the network so that it appears under <em>Screen Mirroring</em> in Control Center.</p>
<p>AirPlay has two modes. <strong>Screen mirroring</strong> sends a copy of everything on your screen. <strong>AirPlay video</strong>, the AirPlay icon inside some video apps, hands a video over to the TV. Apple TV boxes support AirPlay, and some newer smart TVs from Samsung, LG, Sony and Vizio do too.</p>
<p><strong>The catch:</strong> Android TV and Google TV don't support AirPlay out of the box. That's exactly the gap <a href="/tv-mirror/">TV Mirror</a> fills: while it is open, an Android TV or Google TV appears in the iPhone's and Mac's Screen Mirroring list just like an Apple TV. See our <a href="/tv-mirror/iphone-ipad/">iPhone guide</a> and <a href="/tv-mirror/mac/">Mac guide</a>.</p>

<h2>Google Cast: built into every Android TV</h2>
<p>Google Cast is the technology behind Chromecast. It is built into every Android TV and Google TV, which is why those TVs show up in the Cast menu of Android phones and the Chrome browser without installing anything.</p>
<p>Google Cast also has two modes, and they are very different:</p>
<ul>
<li><strong>Casting from an app</strong> (the Cast icon in YouTube and many video apps): the phone tells the TV <em>what</em> to play, and the TV streams it from the internet by itself. Quality is excellent and the phone is free to do other things.</li>
<li><strong>Screen casting</strong> (the Screen Cast button in Quick Settings or <em>Cast my screen</em> in Google Home): the phone sends a live copy of its screen, like AirPlay mirroring.</li>
</ul>
<p>For Android phones there's nothing extra to install. Our <a href="/tv-mirror/android/">Android guide</a> shows where the button is on each brand.</p>

<h2>Miracast: direct, but rare on Android TV</h2>
<p>Miracast connects the sender and the TV directly over Wi-Fi Direct, without going through a router. It's what Windows uses for <em>Cast</em> and <em>Win + K</em> (the "Connect" panel), and many older Android phones offered it as <em>Wireless display</em> or <em>Screen mirroring</em>.</p>
<p><strong>The catch:</strong> most Android TV and Google TV devices don't include a Miracast receiver, so they never appear in the Windows Cast list. That's why TV Mirror uses another route for Windows: you open the address shown on the TV in Chrome or Edge, and the browser does the mirroring. No software to install. See the <a href="/tv-mirror/windows/">Windows guide</a>.</p>

<h2>Why doesn't my TV show up?</h2>
<p>Almost always because the sender and the TV speak different technologies, or because they can't see each other on the network:</p>
<ul>
<li><strong>iPhone/Mac + Android TV:</strong> the TV doesn't speak AirPlay on its own. Open TV Mirror on the TV and it will appear.</li>
<li><strong>Windows + Android TV:</strong> the TV has no Miracast receiver. Use the browser method instead.</li>
<li><strong>Android phone + Android TV:</strong> both speak Google Cast. If the TV doesn't appear, the problem is the network: same Wi-Fi? Guest network? VPN?</li>
<li><strong>Any device on a guest or hotel network:</strong> those networks often block devices from seeing each other, whatever the technology.</li>
</ul>

<h2>Which one gives the best picture?</h2>
<p>For films and videos, the best quality comes from <strong>not mirroring at all</strong>: use the Cast button inside the video app, or simply the app on your TV. Then the TV streams the video directly at full quality. Mirroring is for everything else: photos, apps, games, websites, presentations and anything without a Cast button. Here all three technologies give a similar, very watchable picture on a good Wi-Fi network. See our <a href="/guides/screen-mirroring-lag-wifi-tips/">Wi-Fi tips for smooth mirroring</a>.</p>

<h2>One TV for every device</h2>
<p>With an Android TV or Google TV you already have Google Cast. Add TV Mirror, and the same TV also accepts iPhones, iPads, Macs and Windows PCs, so the whole family can share their screen on one TV, whatever device they have. <a href="%PLAY%">Get TV Mirror on Google Play</a>.</p>
"""))

ARTICLES.append(dict(
    slug="is-my-tv-an-android-tv",
    date="2026-12-02",
    title="Is my TV an Android TV or Google TV? How to check in one minute",
    h1="Is my TV an Android TV or Google TV? How to check",
    desc="How to find out whether your TV runs Android TV or Google TV, which Android version it has, what common brands use, and what to do if your TV is a Samsung, LG or other smart TV.",
    summary="A one-minute check, the common brands, and what to do if your TV isn't one.",
    body="""
<p class="lead">"Smart TV" can mean many different systems. Samsung uses Tizen, LG uses webOS, and many brands use Google's Android TV or Google TV. Apps from Google Play, including TV Mirror, only install on Android TV and Google TV. Here's how to find out what your TV runs in about a minute.</p>

<h2>Check 1: look at the home screen</h2>
<ul>
<li><strong>Google TV:</strong> the home screen has tabs along the top such as <em>For you</em>, <em>Movies</em>, <em>Shows</em> and <em>Apps</em>, and big recommendations from all your streaming services. The Google TV logo often appears when the TV starts.</li>
<li><strong>Android TV:</strong> the home screen shows rows of apps and channels, with a Google search or microphone button at the top left, and a <em>Google Play Store</em> app in the app list.</li>
<li><strong>Not Android:</strong> if there is no Google Play Store anywhere, the TV runs a different system.</li>
</ul>

<h2>Check 2: find the version in Settings</h2>
<ol class="steps">
<li>Press the <strong>settings</strong> button (gear icon) on the remote, or open <em>Settings</em> from the top right of the home screen.</li>
<li>Go to <strong>System</strong> (on some TVs <em>Device Preferences</em>), then <strong>About</strong>.</li>
<li>Look for <strong>Android TV OS version</strong> or <strong>Version</strong>.</li>
</ol>
<p>TV Mirror needs <strong>Android 8.0 or newer</strong>. Almost every Android TV sold since 2018 meets this, and every Google TV does.</p>

<h2>What do the big brands use?</h2>
<div class="table"><table>
<tr><th>Brand</th><th>System</th><th>Google Play apps?</th></tr>
<tr><td>Sony Bravia</td><td>Google TV (older models Android TV)</td><td>Yes</td></tr>
<tr><td>TCL</td><td>Google TV or Android TV on many models; some use other systems</td><td>On Google TV / Android TV models</td></tr>
<tr><td>Philips</td><td>Android TV / Google TV on many models; some use other systems</td><td>On Android / Google TV models</td></tr>
<tr><td>Xiaomi</td><td>Google TV or Android TV</td><td>Yes</td></tr>
<tr><td>Hisense</td><td>Mostly VIDAA; some models Google TV</td><td>Only on Google TV models</td></tr>
<tr><td>Grundig, Arçelik, Toshiba, Sharp</td><td>Varies by model: Android TV, Google TV or other systems</td><td>Check the model</td></tr>
<tr><td>Samsung</td><td>Tizen</td><td>No</td></tr>
<tr><td>LG</td><td>webOS</td><td>No</td></tr>
</table></div>
<p class="muted">Brands change systems between models and years, so always confirm with the checks above.</p>

<h2>Streaming boxes and sticks</h2>
<p>Many people add Google TV to any TV with a small box or stick in an HDMI port:</p>
<ul>
<li><strong>Google TV Streamer and Chromecast with Google TV:</strong> Google TV, Google Play available.</li>
<li><strong>Xiaomi TV Box and TV Stick:</strong> Android TV or Google TV, Google Play available.</li>
<li><strong>NVIDIA Shield TV:</strong> Android TV, Google Play available.</li>
<li><strong>Amazon Fire TV:</strong> its Fire OS is based on Android but has <em>no Google Play Store</em>, so Google Play apps aren't available there.</li>
<li><strong>Apple TV and Roku:</strong> their own systems, no Google Play.</li>
</ul>

<h2>My TV is a Samsung, LG or another non-Android TV</h2>
<p>You still have options:</p>
<ul>
<li>Many recent Samsung and LG TVs support <strong>AirPlay</strong> for iPhones and Macs, and <strong>screen mirroring</strong> for some Android phones, built in. Check your TV's manual.</li>
<li>A <strong>Google TV stick or box</strong> turns any TV with an HDMI port into a Google TV. It adds Google Cast for Android phones and Chrome, and with TV Mirror it also accepts iPhones, iPads, Macs and Windows PCs.</li>
</ul>

<h2>My TV runs Android TV or Google TV. What now?</h2>
<p>You're all set. Your TV already supports Google Cast for Android phones. Install <a href="%PLAY%">TV Mirror from Google Play</a> on the TV to add iPhone, iPad, Mac and Windows mirroring, then follow the guide for your device:</p>
<p><a href="/tv-mirror/iphone-ipad/">iPhone &amp; iPad</a> · <a href="/tv-mirror/mac/">Mac</a> · <a href="/tv-mirror/windows/">Windows</a> · <a href="/tv-mirror/android/">Android</a></p>
<div class="note">Tip: you can install TV Mirror from a phone or computer too. Open its Google Play page while signed in with the same Google account as the TV, tap <em>Install</em> and choose your TV from the device list.</div>
"""))

ARTICLES.append(dict(
    slug="black-screen-when-mirroring",
    date="2026-12-02",
    title="Why is the screen black when I mirror Netflix or other streaming apps?",
    h1="Why do movies turn black when you mirror your screen?",
    desc="Why Netflix, Disney+, Prime Video and other streaming apps show a black screen during screen mirroring, what DRM and HDCP are, and the easy ways to watch on your TV instead.",
    summary="Copy protection explained, and three easy ways to still watch on the TV.",
    body="""
<p class="lead">You start mirroring your phone or laptop to the TV, everything shows up perfectly, and then you press play on a film. The video area goes black, the app shows an error, or you hear sound but see nothing. Your TV isn't broken and neither is your mirroring app. It's copy protection, and it's working as intended.</p>

<h2>What is going on?</h2>
<p>Film studios license their films and series to streaming services on the condition that they're protected against copying. Screen mirroring and screen recording both work by capturing the picture on your screen. To a protection system, there's no difference between "mirroring to my own TV" and "recording a copy of the film". So protected video is simply left out of the capture.</p>
<p>This protection is usually called <strong>DRM</strong> (digital rights management). Apple uses a system called FairPlay, Google uses Widevine, and Microsoft uses PlayReady. Cables have their own version called <strong>HDCP</strong>. They all do the same thing here: the protected video stays on the original screen and nowhere else.</p>

<h2>Which apps does this affect?</h2>
<p>Most subscription and rental services protect their content, for example Netflix, Disney+, Prime Video, Apple TV+, Max and many local services. Purchased or rented films in movie stores are usually protected too. What you see depends on the app and device:</p>
<ul>
<li>A <strong>black rectangle</strong> where the video should be, while the menus and subtitles mirror normally.</li>
<li>An <strong>error message</strong> saying the video can't be played while mirroring or recording.</li>
<li><strong>Sound without a picture.</strong></li>
</ul>
<p>Content that isn't protected mirrors normally: your own photos and videos, most of YouTube, video calls, games, websites and presentations.</p>

<h2>Can a mirroring app get around it?</h2>
<p>No, and a legitimate one won't try. The decision is made by the streaming app or website on the sending device, before anything reaches the TV. No receiver, including TV Mirror, ever gets those pictures. Any app that claims to "unlock" protected streams is breaking the services' terms and should be avoided.</p>

<h2>Three easy ways to watch on the TV anyway</h2>
<h3>1. Use the app on your TV</h3>
<p>This is the best option by far. Android TV and Google TV have Netflix, Disney+, Prime Video, YouTube and many local services in Google Play. Install the app on the TV, sign in once, and you get the best picture and sound, including 4K and surround sound where your plan and TV support it, with no Wi-Fi mirroring in between.</p>
<p>Tip: many TV apps let you sign in by scanning a code with your phone, so you don't have to type a password with the remote.</p>

<h3>2. Use the Cast button inside the app</h3>
<p>On Android phones and in the Chrome browser, many streaming apps have a <strong>Cast</strong> icon. Casting is not mirroring: the app tells the TV which film to play, and the TV streams it directly from the service with full protection intact. Android TV and Google TV support this out of the box. Your phone becomes the remote.</p>

<h3>3. Use mirroring for what it's good at</h3>
<p>Mirroring shines for everything that isn't a protected film: holiday photos and videos, YouTube, browsing recipes together, showing a presentation, playing a mobile game on the big screen, or helping someone with their phone. Our guide on <a href="/guides/show-phone-photos-on-tv/">showing phone photos and videos on the TV</a> has ideas.</p>

<h2>Everything is black, not just the film</h2>
<p>If even the home screen of your phone or computer stays black on the TV, that's a different problem. Try this:</p>
<ol class="steps">
<li>Stop mirroring on the sending device.</li>
<li>Close TV Mirror on the TV and open it again.</li>
<li>Start mirroring again.</li>
</ol>
<p>On Windows, make sure you shared the right tab or screen in the browser's sharing dialog. If the problem continues, see <a href="/tv-mirror/troubleshooting/#black">troubleshooting</a> or <a href="mailto:%EMAIL%">write to us</a>.</p>

<h2>In short</h2>
<p>A black film during mirroring is copy protection, not a fault. Watch protected services through their app on the TV or with their Cast button, and use mirroring for your own photos, videos, apps and presentations.</p>
"""))

ARTICLES.append(dict(
    slug="show-phone-photos-on-tv",
    date="2026-12-02",
    title="How to show photos and videos from your phone on the TV",
    h1="How to show your phone's photos and videos on the TV",
    desc="Show holiday photos and phone videos on the big screen: mirroring from iPhone, Android and laptops to an Android TV or Google TV, slideshow tips, sound and privacy.",
    summary="Holiday photos on the big screen: the steps, slideshow tips and privacy.",
    body="""
<p class="lead">Passing a phone around the room so everyone can squint at holiday photos is nobody's favourite activity. If you have an Android TV or Google TV, you can show your photos and videos on the big screen in a few seconds, with sound, from an iPhone, an Android phone or a laptop.</p>

<h2>Before you start</h2>
<ul>
<li>Connect the phone and the TV to the <strong>same Wi-Fi network</strong>.</li>
<li>For iPhone, iPad, Mac and Windows, install <a href="%PLAY%">TV Mirror</a> on the TV and open it. Android phones can use the Google Cast feature already built into the TV.</li>
<li>Charge your phone or plug it in: an evening of photos uses more battery than usual.</li>
</ul>

<h2>From an iPhone or iPad</h2>
<ol class="steps">
<li>Open TV Mirror on the TV.</li>
<li>On the iPhone, open <strong>Control Center</strong> and tap <strong>Screen Mirroring</strong>.</li>
<li>Choose your TV, shown as <em>TV name (TV Mirror)</em>.</li>
<li>Open the <strong>Photos</strong> app, pick an album and tap the first photo. Turn the phone sideways for landscape photos so they fill the TV.</li>
</ol>
<p>The full steps, with tips for sound and locking, are in our <a href="/tv-mirror/iphone-ipad/">iPhone and iPad guide</a>.</p>

<h2>From an Android phone</h2>
<ol class="steps">
<li>Open <strong>Quick Settings</strong> and tap <strong>Screen Cast</strong> (or <em>Cast</em>, or <em>Smart View</em> on Samsung).</li>
<li>Choose your TV and tap <strong>Start now</strong>.</li>
<li>Open your gallery app (Google Photos, Samsung Gallery or your phone's own) and browse.</li>
</ol>
<p>Using Google Photos? It also has its own Cast button at the top of the screen. Casting from Google Photos sends the pictures to the TV in full resolution and lets you keep the phone for scrolling. See the <a href="/tv-mirror/android/">Android guide</a>.</p>

<h2>From a laptop</h2>
<p>Photos on a Mac or Windows PC can go to the TV too. On a Mac, use Screen Mirroring and choose <em>Use As Separate Display</em> so that the photos are on the TV while your library stays on the laptop. On Windows, open the address shown in TV Mirror in Chrome or Edge, share the entire screen, and open the photos full screen. Guides: <a href="/tv-mirror/mac/">Mac</a> · <a href="/tv-mirror/windows/">Windows</a>.</p>

<h2>Tips for a great photo evening</h2>
<ul>
<li><strong>Make an album first.</strong> Pick the best 30–50 photos into a separate album. It's much more fun than scrolling past screenshots, receipts and fifteen near-identical shots of the same sunset.</li>
<li><strong>Turn on a Focus or Do Not Disturb mode.</strong> Notifications and messages are mirrored too. Turning them off keeps your private messages off the big screen.</li>
<li><strong>Stop the screen from locking.</strong> If the phone locks, the TV stops showing your photos. Set a longer auto-lock time for the evening.</li>
<li><strong>Use landscape.</strong> Photos taken sideways fill the TV. Portrait photos appear in the middle with dark bars on the sides, which is normal, because the picture keeps its shape.</li>
<li><strong>Videos play with sound.</strong> Sound comes out of the TV while mirroring. Use the TV remote for the volume.</li>
<li><strong>Sit close to the router.</strong> Phone videos are heavy. If they stutter, see our <a href="/guides/screen-mirroring-lag-wifi-tips/">Wi-Fi tips for smooth mirroring</a>.</li>
</ul>

<h2>Is it private?</h2>
<p>With TV Mirror, your photos travel directly from your phone to the TV over your own home network. They aren't uploaded anywhere, stored on the TV or sent to us. When you stop mirroring, nothing stays behind on the TV. Read the <a href="/tv-mirror/privacy/">TV Mirror privacy policy</a> for details.</p>

<h2>More than photos</h2>
<p>The same steps work for anything on your phone: a recipe while you cook, a video call with family on the big screen, a mobile game, a presentation, or showing grandparents how an app works. Have fun!</p>
"""))

# ---------------------------------------------------------------- Turkish guide

TR_GUIDE = (
    "TV Mirror Türkçe rehber – iPhone, Mac, Windows ve Android'den Android TV'ye ekran yansıtma",
    "TV Mirror ile iPhone, iPad, Mac, Windows bilgisayar ve Android telefon ekranını Android TV veya Google TV'ye yansıtma: adım adım kurulum, ses, takılma ve sık sorunların çözümü.",
    """
<h1>TV Mirror: Ekran Yansıtma rehberi</h1>
<p class="lead">TV Mirror'ı yalnızca TV'nize kurarsınız. Telefonunuza veya bilgisayarınıza hiçbir şey kurmadan, ev Wi-Fi'niz üzerinden ekranınızı Android TV veya Google TV'nize yansıtırsınız.</p>
<p><a class="btn" href="%PLAY%">Google Play'den indir</a></p>

<h2>Başlamadan önce</h2>
<ul>
<li>TV'niz <strong>Android TV veya Google TV</strong> olmalı (Android 8.0 ve üstü). Samsung (Tizen) ve LG (webOS) TV'lerde Google Play olmadığı için uygulama kurulamaz; bu TV'lere bir Google TV çubuğu takarak aynı özelliği kazanabilirsiniz.</li>
<li>TV ile yansıtacağınız cihaz <strong>aynı Wi-Fi ağında</strong> olmalı. Misafir ağlarında ve bazı otel ağlarında cihazlar birbirini göremez.</li>
<li>TV'de <strong>TV Mirror açık</strong> olmalı. Uygulama arka planda çalışmaz; kapalıyken TV listelerde görünmez.</li>
</ul>

<h2>iPhone ve iPad</h2>
<ol class="steps">
<li>TV'de TV Mirror'ı açın ve ana ekranda bırakın.</li>
<li><strong>Denetim Merkezi</strong>'ni açın: Face ID'li iPhone'larda ve iPad'de sağ üst köşeden aşağı, Ana Ekran düğmeli iPhone'larda alttan yukarı kaydırın.</li>
<li><strong>Ekran Yansıtma</strong>'ya (üst üste iki dikdörtgen) dokunun.</li>
<li>Listeden <em>TV adı (TV Mirror)</em> şeklinde görünen TV'nizi seçin.</li>
</ol>
<p><strong>Düğme yok mu?</strong> iOS 18 ve sonrasında Denetim Merkezi düzenlenebilir. Boş bir alana basılı tutun, <em>Denetim Ekle</em>'ye dokunun ve <em>Ekran Yansıtma</em>'yı geri ekleyin.</p>
<p><strong>İpuçları:</strong> Video ve fotoğraflar için telefonu yan çevirin. Dikey tutulduğunda görüntü ortada, kenarları siyah görünür; bu normaldir, görüntü asla esnetilmez. Sunum yaparken bildirimlerin TV'de görünmemesi için <em>Rahatsız Etme</em>'yi açın. Telefon kilitlenirse yansıtma durur; uzun yayınlarda <em>Ayarlar › Ekran ve Parlaklık › Otomatik Kilit</em> süresini uzatın.</p>

<h2>Mac</h2>
<ol class="steps">
<li>Menü çubuğunda <strong>Denetim Merkezi › Ekran Yansıtma</strong>'yı açın.</li>
<li>TV'nizi seçin.</li>
<li>Aynı görüntü için <em>Yerleşik Ekranı Yansıt</em>'ı, masaüstünü genişletmek için <em>Ayrı Ekran Olarak Kullan</em>'ı seçin.</li>
</ol>
<p>Sunumlarda <em>Ayrı Ekran</em> seçeneği idealdir: slaytlar TV'de, konuşmacı notları Mac'te görünür. Ses TV'ye geçmezse <em>Sistem Ayarları › Ses › Çıkış</em>'tan TV'yi seçin. Yazılar bulanıksa <em>Sistem Ayarları › Ekranlar</em>'dan TV için 1920 × 1080 çözünürlüğü seçin.</p>

<h2>Windows bilgisayar</h2>
<p>Windows'taki <em>Yansıt</em> / Win + K özelliği Miracast kullanır ve çoğu Android TV bunu desteklemez. TV Mirror bunun yerine tarayıcınızı kullanır; hiçbir program kurmanız gerekmez.</p>
<ol class="steps">
<li>Chrome veya Edge'de, TV'de yazan adresi (ör. <code>192.168.1.20:9443</code>) <code>:9443</code> kısmıyla birlikte adres çubuğuna yazın.</li>
<li>İlk seferde çıkan güvenlik uyarısında <strong>Gelişmiş › Devam et</strong>'e tıklayın. TV'niz evinizdeki özel bir cihaz olduğu için tarayıcı sertifikayı tanımaz; bağlantı yine şifrelidir ve evinizin içinde kalır. Uyarıyı her tarayıcıda bir kez onaylamanız yeterlidir.</li>
<li><strong>Ekranı paylaş</strong>'a basın ve neyi paylaşacağınızı seçin.</li>
</ol>
<div class="table"><table>
<tr><th>Seçim</th><th>TV'de görünen</th><th>Ses</th></tr>
<tr><td>Sekme</td><td>Yalnız o tarayıcı sekmesi</td><td>Var (<em>Sekme sesini de paylaş</em>)</td></tr>
<tr><td>Pencere</td><td>Tek bir program penceresi</td><td>Yok</td></tr>
<tr><td>Tüm ekran</td><td>Ekranınızın tamamı</td><td>Var (<em>Sistem sesini de paylaş</em>)</td></tr>
</table></div>
<p>Tarayıcıdaki bir film veya YouTube videosu için yalnızca o sekmeyi paylaşmak en akıcı sonucu verir. Dizüstü bilgisayarınızı şarja takın; pil tasarrufu görüntüyü yavaşlatabilir.</p>

<h2>Android telefon ve tablet</h2>
<p>Android TV ve Google TV'de Google Cast zaten yerleşiktir; Android telefonlar için ek bir şey gerekmez.</p>
<ol class="steps">
<li>Hızlı Ayarlar'ı açın (üstten iki kez aşağı kaydırın).</li>
<li><strong>Ekran Yayınla</strong>, <strong>Yayınla</strong> veya Samsung'da <strong>Smart View</strong>'a dokunun ve TV'nizi seçin.</li>
<li>Düğme yoksa veya TV listede çıkmıyorsa <strong>Google Home</strong> uygulamasında TV'nizi seçip <strong>Ekranımı yayınla</strong>'ya dokunun.</li>
</ol>
<p>Film ve videolar için YouTube gibi uygulamaların kendi <em>Yayınla</em> düğmesini kullanın: TV videoyu internetten tam kalitede kendisi oynatır, telefonunuz serbest kalır.</p>

<h2>Sık karşılaşılan sorunlar</h2>
<h3>TV listede görünmüyor</h3>
<ul>
<li>TV Mirror'ın TV'de açık olduğundan ve <em>Yansıtmaya hazır</em> yazdığından emin olun.</li>
<li>İki cihazın aynı Wi-Fi ağında olduğunu kontrol edin; telefonun mobil veriye geçmediğine bakın.</li>
<li>Telefondaki VPN'i kapatın, Wi-Fi'yi kapatıp açın, gerekirse modemi yeniden başlatın.</li>
<li>Misafir ağı veya modemdeki <em>istemci yalıtımı</em> (AP isolation) cihazların birbirini görmesini engeller.</li>
</ul>
<h3>Görüntü takılıyor</h3>
<ul>
<li>Modem ve TV 5 GHz ağa bağlı olsun; 2.4 GHz daha kalabalık ve yavaştır.</li>
<li>TV'nin kablo (Ethernet) girişi varsa modeme kabloyla bağlayın. En etkili çözüm budur.</li>
<li>Aynı anda büyük indirmeleri ve yedeklemeleri durdurun.</li>
</ul>
<h3>Ses yok</h3>
<ul>
<li>Windows'ta sekme veya tüm ekranı paylaşıp ses kutucuğunu işaretleyin; tek pencere paylaşımında ses gitmez.</li>
<li>TV'nin sesi kısık veya harici bir hoparlöre ayarlı olmasın.</li>
</ul>
<h3>Filmlerde siyah ekran</h3>
<p>Netflix, Disney+, Prime Video gibi servisler telif koruması (DRM) nedeniyle ekran yansıtmayı engeller. Menüler görünür ama video siyah kalır. Bu, servisin tercihidir ve hiçbir yansıtma uygulaması aşamaz. Çözüm: servisin TV uygulamasını kullanın veya uygulamanın <em>Yayınla</em> düğmesine basın.</p>
<h3>Kısa bir gecikme var</h3>
<p>Bu bilinçli bir tercih. Wi-Fi'deki kısa dalgalanmalar takılmaya dönüşmesin diye TV Mirror saniyenin altında küçük bir tampon kullanır. Video, fotoğraf ve sunumlarda görüntü akıcı kalır; hızlı aksiyon oyunları için kablolu bağlantı daha uygundur.</p>

<h2>Reklamlar ve gizlilik</h2>
<p>Ücretsiz sürümde uygulama açılırken kısa bir reklam gösterilebilir; yansıtma sırasında asla reklam gösterilmez ve tek seferlik bir satın alma ile reklamlar kaldırılabilir. Yansıttığınız görüntü ve ses ev ağınızın içinde doğrudan cihazınızdan TV'ye gider; hiçbir sunucuya gönderilmez ve kaydedilmez.</p>

<h2>Yardım</h2>
<p>Sorununuzu çözemediyseniz TV modelinizi, hangi cihazdan yansıttığınızı ve ne gördüğünüzü yazın: <a href="mailto:%EMAIL%">%EMAIL%</a></p>
<p><a href="/tv-mirror/privacy/">Gizlilik politikası</a> · <a href="/tv-mirror/terms/">Kullanım koşulları</a> · <a href="/tv-mirror/">English</a></p>
""")
