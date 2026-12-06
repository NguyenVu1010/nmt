// Project filter on /du-an/: buttons with data-filter show cards whose data-domains contain the id. Pages work without JS.
const filters = document.querySelectorAll('[data-filter]');
const apply = (id) => {
  filters.forEach((b) => b.classList.toggle('on', b.dataset.filter === id));
  document.querySelectorAll('[data-projects] .pcard').forEach((c) => {
    c.hidden = id !== 'all' && !c.dataset.domains.split(' ').includes(id);
  });
};
filters.forEach((b) => b.addEventListener('click', () => { apply(b.dataset.filter); history.replaceState(null, '', b.dataset.filter === 'all' ? '#' : `#${b.dataset.filter}`); }));
if (filters.length && location.hash) {
  const id = location.hash.slice(1);
  if ([...filters].some((b) => b.dataset.filter === id)) apply(id);
}
