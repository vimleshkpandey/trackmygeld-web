# TrackMyGeld — Website

The marketing site for [TrackMyGeld](https://apps.apple.com/app/id6797168965), a private net worth
tracker for iPhone. Static HTML/CSS, no build step, served by nginx.

Pages: `/` (home), `/support`, `/privacy`, `/terms`. The extensionless URLs come from
the `try_files $uri $uri.html` rule in `nginx.conf` — the App Store listing links to
`/privacy` and `/terms`, so that rule must survive any server change.

## 🚀 Quick Start

### Prerequisites
- Cloudflare account with access to `vimleshdev.com` domain
- Web server (Nginx, Apache, or any HTTP server)
- SSH access to your server

### 1. Clone or Download Files
```bash
cd trackmygeld-web
```

### 2. Configure Environment Variables
```bash
export SERVER_IP=your-server-ip-address
export SERVER_USER=ubuntu  # or your server username
```

### 3. Deploy to Server
```bash
docker compose up -d --build
```

### 4. Configure Cloudflare DNS
- Add A record: `trackmygeld` → `YOUR_SERVER_IP` (with Cloudflare proxy)
- Optional: Add CNAME for www subdomain
- Wait for DNS propagation (5-15 minutes)

### 5. Verify
```bash
# After DNS propagates
curl https://trackmygeld.vimleshdev.com
```

## 📁 File Structure

```
TrackMyGeldWeb/
├── index.html                 # Home page
├── support.html               # /support
├── privacy.html               # /privacy — linked from the App Store listing
├── terms.html                 # /terms   — linked from the App Store listing
├── styles.css                 # Shared stylesheet and design tokens
├── icon.svg                   # Favicon / logo mark
├── screenshots/               # Real app screenshots used in the phone frames
├── serve.py                   # Local preview server (mimics the nginx try_files rule)
├── nginx.conf                 # Nginx server configuration
├── Dockerfile                 # Container image
├── docker-compose.yml         # Container orchestration
└── README.md                  # This file
```

## 📋 Key Features

✨ **Modern Design**
- Responsive from 390px up
- Smooth animations and transitions
- Automatic dark mode

🎨 **Design System**
- Tokens in `styles.css`, light and dark via `prefers-color-scheme`
- Reveal-on-scroll that degrades to fully visible without JavaScript
- Real app screenshots in CSS-drawn phone frames

🔒 **Security**
- XSS protection headers
- Content security
- Cloudflare DDoS protection
- HTTPS ready

⚡ **Performance**
- Optimized for fast loading
- Gzip compression
- Static asset caching
- Cloudflare CDN integration

## 🛠️ Configuration

### Update Page Content
Copy and markup live directly in the `.html` files. Colors, spacing, type scale
and every component style live in `styles.css` — change the tokens at the top of
that file rather than hard-coding values in a page.

### Updating App Store Details
The App Store link `https://apps.apple.com/app/id6797168965` appears in both the
nav and the closing CTA of each page. Version, price and requirements shown on
the site (currently free, iOS 26+) come from the live listing:

```bash
curl -s "https://itunes.apple.com/lookup?id=6797168965" | python3 -m json.tool
```

### Custom Domain
The setup uses `trackmygeld.vimleshdev.com`. To use a different domain:
1. Update DNS records in Cloudflare
2. Update `nginx.conf` server_name
3. Update SSL certificate if needed

## 📝 Deployment Options

### Option A: Docker (Recommended)
```bash
docker compose up -d --build
```

### Option B: Cloudflare Pages (Free Hosting)
1. Push to GitHub
2. Connect to Cloudflare Pages
3. Configure custom domain
4. Auto-deploys on git push

### Option C: Manual Deploy
```bash
rsync -av --delete \
  index.html support.html privacy.html terms.html styles.css icon.svg screenshots/ \
  user@server:/var/www/trackmygeld.vimleshdev.com/html/
```

Copy every file, not just `index.html` — the page now depends on `styles.css`,
`icon.svg` and `screenshots/`.

## 🔐 SSL/TLS Setup

### Option 1: Cloudflare Flexible SSL (Easiest)
- Already included with DNS proxy
- Free tier
- No server certificate needed

### Option 2: Let's Encrypt (Full HTTPS)
```bash
sudo certbot certonly --standalone -d trackmygeld.vimleshdev.com
```
Then update nginx.conf to use certificate paths.

## 📊 Analytics & Monitoring

### Cloudflare Analytics
- Available in Cloudflare dashboard
- Free tier includes basic analytics
- Track visitors, requests, threats

### Server Logs
```bash
# View access logs
tail -f /var/log/nginx/trackmygeld_access.log

# View error logs
tail -f /var/log/nginx/trackmygeld_error.log
```

## 🧪 Testing

### Local Testing
```bash
python3 serve.py          # http://localhost:8765
python3 serve.py 3000     # or pick a port
```

Use `serve.py` rather than `python3 -m http.server`: the plain server has no
`try_files` equivalent, so `/privacy`, `/terms` and `/support` all 404 and you
end up testing links that work in production and vice versa.

### DNS Testing
```bash
# Check DNS resolution
nslookup trackmygeld.vimleshdev.com

# Detailed DNS info
dig trackmygeld.vimleshdev.com @1.1.1.1

# Full propagation check
curl -I https://trackmygeld.vimleshdev.com
```

### Performance Testing
```bash
# Load testing with Apache Bench
ab -n 100 -c 10 https://trackmygeld.vimleshdev.com/

# Using wrk
wrk -t12 -c400 -d30s https://trackmygeld.vimleshdev.com/
```

## 🐛 Troubleshooting

### DNS Not Resolving
- Wait 5-15 minutes for propagation
- Check Cloudflare dashboard records are saved
- Verify with `nslookup` or `dig`

### Site Not Accessible
- Check server IP is correct in DNS
- Verify firewall allows ports 80/443
- Check nginx is running: `sudo systemctl status nginx`
- Review logs: `sudo tail -f /var/log/nginx/trackmygeld_error.log`

### SSL Certificate Issues
- Use Cloudflare Flexible SSL for quick setup
- Or install Let's Encrypt certificate
- Update nginx.conf with certificate paths

### Nginx Config Errors
```bash
# Test configuration
sudo nginx -t

# Reload after fixes
sudo systemctl reload nginx
```

## 📚 Next Steps

1. **Customize Content**
   - Edit copy in the `.html` files
   - Adjust tokens in `styles.css`

2. **Add a proper OG image**
   - `og:image` currently points at a tall app screenshot
   - A 1200×630 card would preview far better on social
   - Add backend for email storage
   - Set up notification emails

3. **Add Analytics**
   - Google Analytics
   - Mixpanel
   - Plausible

4. **Prepare Full Launch**
   - Develop application
   - Set up user authentication
   - Prepare launch announcement

5. **Monitor Performance**
   - Set up error tracking (Sentry)
   - Monitor uptime
   - Track user analytics

## 🔗 Resources

- [Cloudflare Documentation](https://developers.cloudflare.com/)
- [Nginx Documentation](https://nginx.org/en/docs/)
- [Let's Encrypt](https://letsencrypt.org/)
- [Mozilla Developer Network](https://developer.mozilla.org/)

## 📄 License

Free to use and modify for your project.

## 📞 Support

Questions or issues? Email trackmygeld@vimleshpandey.com

---

**Last Updated:** August 28, 2026  
**Domain:** trackmygeld.vimleshdev.com  
**Status:** Live on the App Store 🚀
