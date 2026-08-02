# TrackMyGeld — Website

A modern, responsive "coming soon" landing page for TrackMyGeld with DNS setup via Cloudflare and email notification signup.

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
./deploy.sh
```

### 4. Configure Cloudflare DNS
Follow the detailed steps in [CLOUDFLARE_SETUP.md](CLOUDFLARE_SETUP.md):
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
├── index.html                 # Coming soon landing page
├── nginx.conf                 # Nginx server configuration
├── deploy.sh                  # Automated deployment script
├── cloudflare-dns.json        # DNS configuration reference
├── CLOUDFLARE_SETUP.md        # Detailed setup guide
├── apache.conf                # Apache configuration (alternative)
├── .gitignore                 # Git ignore file
└── README.md                  # This file
```

## 📋 Key Features

✨ **Modern Design**
- Beautiful gradient background
- Smooth animations and transitions
- Mobile responsive
- Dark theme support ready

📧 **Email Signup**
- Simple email collection form
- Client-side validation
- Success feedback
- No backend required (can be enhanced)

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

### Update Landing Page Content
Edit `index.html` to:
- Change the main heading and subtitle
- Update feature descriptions
- Modify colors and styling
- Add your social media links

### Email Collection Backend
Currently, the form uses client-side JavaScript. For production:

```javascript
// Option 1: Use Mailchimp API
// Option 2: Use a simple backend service
// Option 3: Use serverless functions (Cloudflare Workers)
```

### Custom Domain
The setup uses `trackmygeld.vimleshdev.com`. To use a different domain:
1. Update DNS records in Cloudflare
2. Update `nginx.conf` server_name
3. Update SSL certificate if needed

## 📝 Deployment Options

### Option A: Traditional Server (Recommended for starting)
```bash
SERVER_IP=192.168.1.100 SERVER_USER=ubuntu ./deploy.sh
```

### Option B: Cloudflare Pages (Free Hosting)
1. Push to GitHub
2. Connect to Cloudflare Pages
3. Configure custom domain
4. Auto-deploys on git push

### Option C: Manual Deploy
```bash
scp index.html user@server:/var/www/trackmygeld.vimleshdev.com/html/
```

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
# Simple Python server
python3 -m http.server 8000

# Or using Node.js
npx http-server
```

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
   - Edit messaging in index.html
   - Add your branding/colors
   - Update social links

2. **Set Up Email Collection**
   - Choose email service (Mailchimp, SendGrid, etc.)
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

Questions or issues? Check [CLOUDFLARE_SETUP.md](CLOUDFLARE_SETUP.md) for detailed troubleshooting.

---

**Last Updated:** August 1, 2026  
**Domain:** trackmygeld.vimleshdev.com  
**Status:** Coming Soon 🚀
