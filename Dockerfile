FROM nginx:alpine

WORKDIR /usr/share/nginx/html

# Copy the HTML files. Globbed rather than listed one by one so a new page
# can't be added to the repo and silently left out of the image — which is
# how /privacy and /terms ended up serving the coming-soon placeholder.
COPY *.html ./

# Stylesheets and assets
COPY styles.css ./
COPY icon.svg ./

# Product screenshots used by the landing page. These were previously
# referenced by an absolute path on the author's machine, so they 404'd
# for every real visitor and the "See TrackMyGeld in action" section
# rendered empty.
COPY screenshots ./screenshots

# Copy nginx configuration
COPY nginx.conf /etc/nginx/nginx.conf

# Expose port 80
EXPOSE 80

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=10s --retries=3 \
  CMD wget --quiet --tries=1 --spider http://localhost/health || exit 1

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
