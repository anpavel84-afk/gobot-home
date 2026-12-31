"""Named device intent is not proof of a working/authorized EKAZA adapter."""
import pytest
from gobot.quick_intents import resolve_quick
from gobot.local_tools import LocalTools
from gobot.memory import Memory
from gobot.models import ChatRequest


@pytest.mark.parametrize('alias',['Кондей','Кондиционер','Кондёр','Кондер','Кондик','Кандей','Конде','Конди','Канди','Кэнди','Candy'])
@pytest.mark.parametrize('verb,state',[('включи','on'),('выключи','off'),('включить','on'),('выключить','off')])
def test_named_target_carries_explicit_state_but_cannot_execute_without_adapter(alias,verb,state,settings):
    text=f'{verb} {alias}'
    quick=resolve_quick(text)
    assert quick.status=='unavailable' and quick.executor=='skill_readiness'
    assert quick.slots['capability']=='smart_home.ekaza_air_conditioner'
    assert quick.slots['desired_state']==state
    assert quick.slots['device_alias']=='Кондиционер'
    result=LocalTools(Memory(settings.db)).execute(quick.executor,ChatRequest(text=text,remember=False),quick.slots)
    assert result.evidence['abstained'] and not result.evidence['verified']
    assert 'не отправлена' in result.text and 'EKAZA' in result.text


@pytest.mark.parametrize('text',['не включай Канди','потом включи Канди',
    'если холодно, выключи Канди','как сказать «включи Канди»',
    'включи Candy и выключи свет','включи Tomada','включи конфеты'])
def test_other_or_non_action_speech_does_not_bind_candy(text):
    quick=resolve_quick(text)
    assert not quick or quick.slots.get('capability')!='smart_home.ekaza_air_conditioner'


def test_wake_and_politeness_wrappers_preserve_target():
    quick=resolve_quick('София, включи Candy, пожалуйста!')
    assert quick.slots['capability']=='smart_home.ekaza_air_conditioner'
    assert quick.slots['desired_state']=='on'
