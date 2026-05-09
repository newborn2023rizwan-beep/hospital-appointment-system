/* =============================================================
   MediCare Hospital — main.js
   Lightweight JS helpers for the public-facing pages
   ============================================================= */

document.addEventListener('DOMContentLoaded', function () {

    /* ── 1. Auto-dismiss flash alerts after 4 seconds ── */
    document.querySelectorAll('.alert.alert-dismissible').forEach(function (alert) {
        setTimeout(function () {
            var bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
            if (bsAlert) bsAlert.close();
        }, 4000);
    });

    /* ── 2. Booking form: loading spinner on submit ── */
    var bookingForm = document.getElementById('bookingForm');
    if (bookingForm) {
        bookingForm.addEventListener('submit', function () {
            var btn = bookingForm.querySelector('button[type="submit"]');
            if (btn) btn.classList.add('loading');
        });
    }

    /* ── 3. Smooth scroll for anchor links ── */
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            var target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            }
        });
    });

    /* ── 4. Navbar active link highlight ── */
    var path = window.location.pathname;
    document.querySelectorAll('.navbar .nav-link').forEach(function (link) {
        if (link.getAttribute('href') === path) {
            link.classList.add('active');
        }
    });

    /* ── 5. Confirm dialogs for admin action buttons ── */
    document.querySelectorAll('[data-confirm]').forEach(function (el) {
        el.addEventListener('click', function (e) {
            if (!confirm(this.dataset.confirm)) e.preventDefault();
        });
    });

});
