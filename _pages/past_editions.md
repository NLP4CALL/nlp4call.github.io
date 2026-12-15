---
title: Past editions
permalink: /past_editions/
redirect_from: /current/past_editions/
---

# Past editions


<ul>
  {% for edition in site.data.editions %}
    <li class="prettylistitem">
      <h2><a href="{{ edition.year | prepend: '/past_editions/' | append: '/' | relative_url }}">NLP4CALL {{ edition.year }}</a></h2>
      <p>{{edition.long_name}}<br>{{edition.co_located}}, {{edition.place}}, {{edition.date}}, {{edition.year}}</p>
      {% if edition.proceedings_url == "None" %}
        <p>Proceedings coming soon...</p>
      {% else %}
        <p><a href="{{ edition.proceedings_url }}">Proceedings available here</a></p>
      {% endif %}
      
    </li>
  {% endfor %}
</ul>