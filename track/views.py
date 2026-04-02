def track_page(request):
    reference = request.GET.get('ref')  # grab reference from URL
    status = None

    if reference:
        # Possible statuses
        statuses = ["Received", "Assigned", "Dispatched", "Resolved"]
        # Optional: consistent status per reference
        status = statuses[hash(reference) % len(statuses)]

    return render(request, 'reports/track.html', {
        'reference': reference,
        'status': status
    })