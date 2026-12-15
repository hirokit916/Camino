// Temporary closure (Dec 2026): every request gets a short "closed" page with
// HTTP 503, so search engines treat it as temporary and keep the pages indexed.
// To reopen the site, delete this file and push.

export const config = { matcher: '/:path*' };

const HTML = `<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Camino｜一時休止中</title>
<style>
html,body{margin:0;height:100%}
body{display:flex;align-items:center;justify-content:center;background:#fdfcfa;color:#0b1f4b;font-family:"Hiragino Mincho ProN","Yu Mincho",serif;text-align:center;padding:24px;box-sizing:border-box}
h1{font-size:28px;font-weight:600;letter-spacing:.06em;margin:0 0 18px}
p{font-family:"Hiragino Sans","Yu Gothic",sans-serif;font-size:15px;line-height:1.9;margin:0;color:#3a4766}
.en{margin-top:14px;font-size:13.5px;color:#6b7690}
</style></head>
<body><main><h1>Camino</h1>
<p>ただいまサイトを一時休止しています<br>再開までしばらくお待ちください</p>
<p class="en">This site is temporarily closed. Please check back soon.</p>
</main></body></html>`;

export default function middleware() {
  return new Response(HTML, {
    status: 503,
    headers: {
      'content-type': 'text/html; charset=utf-8',
      'cache-control': 'no-store',
      'retry-after': '604800',
    },
  });
}
