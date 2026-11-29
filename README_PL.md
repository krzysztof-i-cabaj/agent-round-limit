# 🔁 Agent Round Limit — czy Twoje AI kręci się w kółko?

[![Film](https://img.shields.io/badge/YouTube-29.11.2026-FF0000)](https://youtu.be/ZP1OE0oraYw)
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue)]()
[![Zależności](https://img.shields.io/badge/Zale%C5%BCno%C5%9Bci-brak-success)]()
[![Tylko odczyt](https://img.shields.io/badge/Skrypt-tylko_odczyt-success)]()
[![Licencja](https://img.shields.io/badge/Licencja-MIT-F1C40F)](LICENSE)

> 🎯 Materiał do filmu **„Mój agent ma limit rund”**: jak sprawdzić, czy praca z AI nie zamieniła się w niekończące się
> poprawki, i co z tym zrobić. Na start nie potrzebujesz żadnych specjalnych narzędzi. 🇬🇧 [English version](README.md)
>
> 🎬 Film: https://youtu.be/ZP1OE0oraYw · 📖 [Słowniczek](docs/glossary_PL.md) · ❓ [Częste pytania](#-częste-pytania)

## 🧩 Problem

Prosisz AI o tekst i dostajesz prawie dobry. *Jeszcze trochę popraw. I jeszcze.* Nic się nie psuje, każda odpowiedź wygląda
dobrze, a po godzinie nadal siedzisz nad tym samym akapitem.

Nazywam to **pętlą poprawek**. Nie wygląda jak błąd, wygląda jak praca, i dlatego nikt jej nie zatrzymuje.

Wyobraź sobie malarza, któremu płacisz od godziny. Odrobinę jaśniej. Jednak cieplej. Każda warstwa jest poprawna, nikt nie
popełnił błędu, a pieniądze znikają, zanim ktokolwiek powie, że ściana jest gotowa.

Trzy słowa, które tu spotkasz:

| Słowo | Znaczenie |
|---|---|
| **Agent** | Taka sama AI jak w czacie, tylko że sama czyta i zmienia pliki, krok po kroku |
| **Runda** | Jedna prośba z odpowiedzią |
| **Token** | Mały kawałek tekstu. Usługi AI liczą i rozliczają się w tokenach; przy każdej odpowiedzi cała rozmowa jest czytana od nowa, więc długie rozmowy kosztują więcej |

Pozostałe słowa z filmu (krok, porażka narzędzia, pętla błędów, hook, hamulec, próg, subagent, plik reguł recenzenta)
wyjaśniam z przykładami w 📖 [słowniczku](docs/glossary_PL.md).

## 🧭 Wybierz swoją drogę

| Twoja sytuacja | Droga |
|---|---|
| Używam AI tylko w czacie | [Droga 1: bez narzędzi](#-droga-1-bez-narzędzi-dowolny-czat-z-ai) |
| Używam Claude Code i chcę zobaczyć liczby | [Droga 2: skrypt](#-droga-2-skrypt-claude-code) |
| Używam Claude Code i wolę nie uruchamiać cudzego kodu | [Droga 3: ręcznie](#-droga-3-ręcznie-claude-code) |

## 💬 Droga 1: bez narzędzi (dowolny czat z AI)

1. Otwórz ostatnią długą rozmowę z AI.
2. Policz, ile razy poprosiłeś o poprawkę tego samego.
3. Więcej niż pięć? To pętla poprawek.

## 🤖 Droga 2: skrypt (Claude Code)

Claude Code zapisuje każdą rozmowę w pliku `.jsonl` w katalogu `~/.claude/projects`. Skrypt tylko czyta te pliki.
Niczego nie zmienia i nigdzie niczego nie wysyła. Przy długiej historii może to potrwać minutę lub dwie.

1. Pobierz repo: zielony przycisk **Code → Download ZIP** i rozpakuj, albo `git clone https://github.com/krzysztof-i-cabaj/agent-round-limit`.
2. Sprawdź Pythona: `python --version` (potrzebny 3.8 lub nowszy; na Windows zadziała też `py --version`).
3. W katalogu repo uruchom:

```bash
python three_numbers.py
```

Przykład ze **zmyślonymi liczbami**:

```text
session   steps  max edits of 1 file  failures  file
1a2b3c4d    412                   12         6  chapter-2.md
5e6f7a8b    118                    3         1  notes.md

sessions: 2 | steps per session: median 265, max 412
revision loops (one file edited 5+ times in a session): 1 | record: 12
tool failures: 7 of 530 steps (1.3%)
```

Opcje: `--top 5` pokazuje mniej sesji, `--threshold 3` zmienia próg pętli, `--dir <katalog>` czyta inny katalog.

**Jak to czytać:**

| Liczba | Co mówi |
|---|---|
| Kroki na sesję (`steps`) | Jak długo agent pracuje w jednej rozmowie. Krok to jedno wywołanie narzędzia |
| Edycje jednego pliku (`max edits`) | Ile razy agent zmienił ten sam plik. Od 5 w górę to pętla poprawek |
| Porażki narzędzi (`failures`) | Ile wywołań narzędzi skończyło się błędem, np. brak pliku, polecenie z błędem, odmowa zgody ([więcej w słowniczku](docs/glossary_PL.md)) |

Dużo edycji i mało porażek to układ z filmu: pętla poprawek, a nie pętla błędów.

**Liczby mogą wyjść gorzej, niż się spodziewasz.** Skrypt czyta całą historię, a nie jeden tydzień, i jako porażki liczy też
odmowy. Pięć edycji jednego pliku może być też zupełnie normalną pracą: to wskazówka, nie wyrok.

Wynik pokazuje nazwy plików z Twoich projektów, więc sprawdź go, zanim komuś go pokażesz.

## ✋ Droga 3: ręcznie (Claude Code)

Wybierz jeden plik sesji z `~/.claude/projects/<projekt>/` i policz edycje.

**Git Bash, Linux, macOS:**

```bash
grep -o '"id":"[^"]*","name":"Edit"' SESJA.jsonl | sort -u | wc -l
```

**PowerShell:**

```powershell
((Select-String -Path SESJA.jsonl -Pattern '"id":"[^"]*","name":"Edit"' -AllMatches).Matches.Value | Sort-Object -Unique).Count
```

To liczy wszystkie `Edit` w sesji, ze wszystkich plików, więc traktuj wynik jako przybliżony. Ten sam blok potrafi wystąpić
w zapisie dwa razy, dlatego polecenia usuwają powtórzenia. Skrypt jest dokładniejszy: liczy osobno dla każdego pliku.

## 🛠️ Co z tym zrobić

Te trzy zasady działają w każdym narzędziu:

1. **Po piątej poprawce stań.** Nie proś o szóstą.
2. **Napisz od nowa, czego naprawdę chcesz, i zacznij czystą rozmowę.** Stara ciągnie za sobą wszystkie poprzednie próby.
3. **Uwagę, którą powtarzasz, zapisz raz**, w jednym miejscu, i wklejaj ją na początku. Szablon: [`templates/recurring-notes.md`](templates/recurring-notes.md).

Szablon do skopiowania:

```markdown
## Co jest ważne
- Przykład: odpowiadaj krótko, bez wstępów.

## Czego nie ruszać
- Przykład: nie zmieniaj nazw plików.

## Błędy już raz zapłacone
- Przykład: wynik sprawdzaj odczytem, nie zakładaj, że się udało.
```

Z agentem dopisz jedno zdanie do jego instrukcji, na przykład do pliku `CLAUDE.md` w katalogu projektu
([`templates/agent-instruction.md`](templates/agent-instruction.md)):

```markdown
Po 5 edycjach tego samego pliku w jednej sesji zatrzymaj się. Opisz, co się powtarza,
zaproponuj inne podejście i poczekaj na moją odpowiedź, zanim znowu zmienisz ten plik.
```

To zdanie jest tylko prośbą i agent może o nim zapomnieć. Kolejny krok to liczenie poza agentem, na przykład hookiem: małym
skryptem, który Claude Code uruchamia przy każdym ruchu agenta. Jak to działa u mnie, pokazuję w filmie.

## 📊 Moje liczby z filmu

Żebyś miał z czym porównać. To jeden człowiek, jeden komputer, praca głównie nad filmami, kursem i skryptami.

| Pomiar | Przed hamulcem (1 tydzień) | Z hamulcem (11 dni, zwykła praca) |
|---|---|---|
| Kroki agenta | 9 833 w 57 sesjach | ponad 2× więcej pracy w sumie: 22,5 tys. kroków, 137 sesji |
| Porażki narzędzi | 1,6% | nadal poniżej 2% |
| Pętle poprawek (plik 5+ razy w sesji) | ok. 90, czyli ok. 9 na 1000 kroków | niecałe 6 na 1000 kroków |
| Rekord edycji jednego pliku | 37 | 28 |
| Najdłuższa sesja | 1 406 kroków | 442 kroki |

Dwa duże nowe zadania (kurs i pakiet zabezpieczeń) liczyłem osobno: tam pętli było więcej, a rekord wzrósł do 52, bo świadomie
pisałem „kontynuuj”. Hamulec zapytał w sumie 209 razy. Dlatego porównuję zwykłą pracę z podobną pracą sprzed hamulca, a nie gołe sumy.

## ❓ Częste pytania

**Mam wynik inny niż w filmie. Coś jest nie tak?**
Raczej nie. Skrypt czyta całą Twoją historię, a mój pomiar w filmie obejmował jeden tydzień i pochodził z logu hooków.
Inny rodzaj pracy daje inne liczby: kod z testami kręci się mniej niż teksty, grafika czy filmy.

**Skrypt pisze „No sessions found”.**
Na tym komputerze nie ma zapisów Claude Code albo leżą gdzie indziej. Domyślny katalog to `~/.claude/projects`
(na Windows `C:\Users\<Ty>\.claude\projects`). Inny katalog podasz przez `--dir`.

**Używam ChatGPT, Copilota albo Cursora. Skrypt mi zadziała?**
Nie, czyta tylko format Claude Code. Dla Ciebie jest [Droga 1](#-droga-1-bez-narzędzi-dowolny-czat-z-ai) i zasady z sekcji
„Co z tym zrobić”: działają w każdym narzędziu.

**Czy skrypt coś wysyła albo zmienia?**
Nie. Tylko otwiera pliki do odczytu i wypisuje wynik na ekran. Ma ok. 100 linii, możesz go przeczytać przed uruchomieniem.

**Czy liczy też subagentów?**
Nie. Liczy główne sesje w katalogach projektów. Pracę subagentów Claude Code zapisuje w osobnych plikach
(podkatalog `subagents` przy sesji), których skrypt nie czyta.

**Wyszło mi dużo pętli poprawek. Co robić?**
Najpierw zobacz, który plik prowadzi w kolumnie `file`. Jeśli to tekst, który sam ciągle poprawiasz, zacznij od trzech zasad
niżej i zdania dla agenta. Pięć edycji to wskazówka, nie wyrok.

**Gdzie jest hamulec z filmu?**
To mój prywatny hook i nie ma go w tym repo. Najprostszy zamiennik to [zdanie dla agenta](templates/agent-instruction.md).
Jak działa hook, opisuję w [słowniczku](docs/glossary_PL.md).

## 📁 Co jest w repo

| Ścieżka | Co to jest |
|---|---|
| `three_numbers.py` | Skrypt, tylko biblioteka standardowa Pythona |
| `templates/` | Zdanie dla agenta i szablon uwag |
| `docs/glossary_PL.md` | Słowniczek: wszystkie pojęcia z filmu prostymi słowami |
| `tests/` | Testy na zmyślonych zapisach rozmów |

Moich własnych narzędzi z filmu w tym repo nie ma.

## ✅ Sprawdź, czy działa

```bash
python -m unittest discover tests
```

Oczekiwany wynik: `OK`. Testy używają zmyślonych plików i nie dotykają Twoich prawdziwych rozmów.

## ⚠️ Ważne uwagi

- Format zapisów należy do Claude Code i może się zmienić. Jeśli liczby wyglądają dziwnie, zgłoś to w Issues.
- Próg pięciu to reguła z mojej pracy, a nie zmierzony limit dla każdego.

## 🔗 Źródła

- 🎬 Film „Mój agent ma limit rund”: https://youtu.be/ZP1OE0oraYw
- ▶️ Short, od którego to się zaczęło (dwa agenty, ponad 50 rund w jedną noc): https://youtube.com/shorts/cLP6MDkCI_0
- 📰 Anthropic, „Solving code review at Anthropic”: https://claude.dev/blog/solving-code-review-at-anthropic/

---
Krzysztof Cabaj · KCB Consulting · licencja MIT
