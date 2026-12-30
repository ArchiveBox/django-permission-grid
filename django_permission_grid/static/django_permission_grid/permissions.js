// Django renders form.media in the head, before the checkboxes exist.
document.addEventListener('DOMContentLoaded', () => {
    // All is a shortcut for Django's four model permissions. Keep custom
    // permissions independent and submit only the original, named inputs.
    for (const row of document.querySelectorAll('.permission-actions')) {
        const all = row.querySelector('[data-permission-all]')
        const actions = [...row.querySelectorAll('[data-action]')].filter(input =>
            ['view', 'add', 'change', 'delete'].includes(input.dataset.action))
        if (!all || actions.length !== 4) continue
        const sync = () => {
            all.checked = actions.every(input => input.checked)
            all.indeterminate = !all.checked && actions.some(input => input.checked)
        }
        all.disabled = actions.some(input => input.disabled)
        all.parentElement.hidden = false
        row.addEventListener('change', event => {
            if (event.target === all) for (const input of actions) input.checked = all.checked
            sync()
        })
        sync()
    }
})

document.addEventListener('keydown', event => {
    if (event.key === 'Enter' && event.target.matches('.permission-list input[type=search]')) event.preventDefault()
})
document.addEventListener('input', event => {
    if (!event.target.matches('.permission-list input[type=search]')) return
    const term = event.target.value.trim().toLowerCase()
    for (const row of event.target.closest('.permission-list').querySelectorAll('.permission-row')) {
        row.hidden = !row.textContent.toLowerCase().includes(term)
    }
})
