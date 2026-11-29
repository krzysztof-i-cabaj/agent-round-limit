# 📖 Słowniczek — Mój agent ma limit rund

[![Film](https://img.shields.io/badge/YouTube-29.11.2026-FF0000)](https://youtu.be/ZP1OE0oraYw)
[![Pojęcia](https://img.shields.io/badge/Pojęcia_z_filmu-21-blue)]()
[![Język](https://img.shields.io/badge/Język-prosty-success)]()

> 🎯 Każde słowo z filmu w kilku zdaniach, z przykładem i bez żargonu. Jeśli w filmie coś mignęło za szybko, tu jest
> wyjaśnione spokojnie. 🇬🇧 [English version](glossary.md) · ⬅️ [README](../README_PL.md)

## 🤖 Agent i jego praca

| Słowo | Co to znaczy |
|---|---|
| **Agent** | Taka sama AI jak w czacie, tylko z „rękami”: sama czyta pliki, zmienia je i uruchamia polecenia, krok po kroku. Claude Code to agent działający w terminalu. |
| **Narzędzie** | Jedna czynność, którą agent umie wykonać: przeczytać plik (`Read`), zmienić fragment pliku (`Edit`), zapisać cały plik (`Write`), uruchomić polecenie w terminalu (`Bash`). Agent nie dotyka plików inaczej niż przez narzędzia. |
| **Krok** (wywołanie narzędzia) | Jedno użycie narzędzia, np. „przeczytaj `rozdzial-3.md`”. Najmniejsza jednostka pracy, którą da się policzyć. Prośba „dopisz akapit” to zwykle kilka kroków: odczyt, edycja, czasem druga edycja. |
| **Runda** | Jedna prośba z odpowiedzią. W czacie: Twoja wiadomość i odpowiedź AI. U agenta w jednej rundzie mieści się wiele kroków. |
| **Sesja** | Jedna rozmowa z agentem, od otwarcia do zamknięcia. Claude Code zapisuje każdą sesję w osobnym pliku `.jsonl`. |
| **Token** | Mały kawałek tekstu, na którym pracuje model: słowo, jego część albo znak. Usługi AI liczą i rozliczają się w tokenach. Przy każdej odpowiedzi model czyta całą rozmowę od nowa, więc długa sesja kosztuje coraz więcej. |
| **Commit** | Zapisana wersja pracy w systemie kontroli wersji git. W filmie to „średnia runda”: kilka kroków zakończonych zapisem. |

## ⚠️ Błędy i pętle

| Słowo | Co to znaczy |
|---|---|
| **Porażka narzędzia** | Krok, który się nie udał: narzędzie zwróciło błąd zamiast wyniku. Przykłady: agent chce przeczytać plik, którego nie ma; polecenie w terminalu kończy się błędem; edycja nie trafia, bo szukany fragment tekstu w pliku wygląda inaczej; Ty albo zabezpieczenie odmawiacie zgody na krok. W zapisie sesji taki wynik ma znacznik `is_error`, i to właśnie liczy skrypt. |
| **Odsetek porażek** | Porażki podzielone przez wszystkie kroki. W filmie: 154 porażki na 9 833 kroki, czyli 1,6%. Mało porażek znaczy, że agent rzadko się myli w tym, co robi. Nie znaczy, że robi to, czego chcesz. |
| **Pętla błędów** | Agent próbuje, dostaje błąd, próbuje tak samo, znowu błąd. Widać ją od razu: dużo porażek i ta sama komenda powtarzana raz po raz. W moim pomiarze prawie jej nie było (ta sama komenda trzy razy z rzędu: 2 razy na tydzień). |
| **Pętla poprawek** | Wszystko się udaje, a praca się nie kończy: „jeszcze trochę popraw”, „i jeszcze”. Każdy krok jest poprawny, dlatego tej pętli nie widać w błędach. Widać ją w liczbie zmian tego samego pliku. |
| **Edycje jednego pliku** | Ile razy w jednej sesji agent zmienił ten sam plik. Od 5 w górę nazywam to pętlą poprawek. Rekord z filmu: 37 edycji jednego pliku z kodem w jednej sesji, 0 nieudanych. |
| **Pętle na 1000 kroków** | Liczba pętli poprawek podzielona przez liczbę kroków, razy tysiąc. Dzięki temu da się porównać okresy z różną ilością pracy. W filmie: ok. 9 przed hamulcem, niecałe 6 z hamulcem w zwykłej pracy. |
| **Render** | Zamiana projektu filmu albo grafiki w gotowy plik, np. MP4. Trwa długo, więc każdy render „na próbę” to droga runda. Dlatego jeden z hamulców liczy rendery: po trzecim w jednej rundzie poprawek agent pokazuje wynik i czeka. |

## 🛑 Kontrola

| Słowo | Co to znaczy |
|---|---|
| **Hook** | Mały skrypt, który Claude Code uruchamia sam przy określonym zdarzeniu, np. przed każdym użyciem narzędzia. Może zapisać, co się stało, zapytać albo zablokować krok. Działa obok agenta, więc agent go nie „zapomni”. |
| **Log hooków** | Zapis, który prowadzi hook: każdy krok agenta z godziną, narzędziem i wynikiem. Z niego policzyłem kroki, porażki i edycje. |
| **Hamulec** | Mój hook, który liczy w sesji edycje jednego pliku, rendery i kroki. Po przekroczeniu progu zatrzymuje agenta i każe zapytać mnie, czy jechać dalej. To hamulec, nie blokada: jedno „kontynuuj” i praca idzie dalej. Kodu hamulca nie ma w tym repo. |
| **Próg** | Liczba, od której hamulec pyta, np. 5 albo 10 edycji jednego pliku. To reguła z mojej pracy, a nie zmierzony limit dla każdego. Dobierz własny. |
| **Przekazanie pracy** (handoff) | Krótka notatka na koniec sesji: co zrobione, co ustalone, jaki jest następny krok. Nowa sesja zaczyna od niej zamiast od długiej starej rozmowy. Trzeci hamulec (ok. 300 kroków albo 5 zadań) kończy się właśnie przekazaniem pracy i nową sesją. |
| **Subagent** | Pomocniczy agent, któremu agent główny zleca jedno małe zadanie, np. jeden rozdział. W filmie hamulec nie zatrzymywał subagentów, bo o kolejnej rundzie decyduje agent główny. |
| **Plik reguł recenzenta** | Plik z uwagami, które już raz zapłaciłem: co jest naprawdę ważne, czego nie zgłaszać, jakie błędy się powtarzały. Agent-recenzent czyta go przed każdą oceną, więc starej uwagi nie trzeba powtarzać w nowej rundzie. Szablon na start: [`templates/recurring-notes.md`](../templates/recurring-notes.md). |

## 🔗 Gdzie to w repo

| Pojęcie | Gdzie je policzysz albo użyjesz |
|---|---|
| kroki, edycje jednego pliku, porażki | [`three_numbers.py`](../three_numbers.py), opis wyniku w [README](../README_PL.md#-droga-2-skrypt-claude-code) |
| pętla poprawek bez narzędzi | [Droga 1 w README](../README_PL.md#-droga-1-bez-narzędzi-dowolny-czat-z-ai) |
| zdanie dla agenta zamiast hooka | [`templates/agent-instruction.md`](../templates/agent-instruction.md) |

---
Krzysztof Cabaj · KCB Consulting · licencja MIT
