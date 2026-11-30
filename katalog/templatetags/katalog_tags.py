from django import template

register = template.Library()


@register.filter
def delka_mmss_k7(sekundy):
    minuty = sekundy // 60
    zbytek = sekundy % 60

    return f'{minuty}:{zbytek:02d}'