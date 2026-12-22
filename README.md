# Operación Multiverso - STARK-CI

![STARK-CI](https://github.com/dvdvalencia3009-blip/stark-multiverso-actions/actions/workflows/stark-ci.yml/badge.svg)

## 1. Datos del proyecto

- Alumno: David (PENDIENTE: apellidos)
- Grupo: PENDIENTE
- Repositorio: https://github.com/dvdvalencia3009-blip/stark-multiverso-actions
- Fecha: 22/12/2026

## 2. Objetivo

El programa es sencillo: un diccionario con universos de Marvel y unas funciones para consultar, contar y añadir héroes. Lo importante de la práctica es lo que hay alrededor. Cada vez que subo algo a `main` o abro una Pull Request, GitHub ejecuta las pruebas por su cuenta y me dice si he roto algo.

Para probarlo en local:

```
python multiverso.py
python -m unittest discover -s tests -v
```

## 3. Estructura del proyecto

```
.github/workflows/stark-ci.yml   el workflow
heroes/__init__.py               vacío, lo pide el enunciado
tests/test_multiverso.py         las pruebas
multiverso.py                    el programa
generar_informe.py               crea informe_multiverso.txt
capturas/                        las imágenes de este README
```

`informe_multiverso.txt` está en el `.gitignore` porque se genera solo en cada ejecución.

## 4. GitHub Actions

### 4.1. ¿Qué es un workflow?

Es un archivo YAML guardado en `.github/workflows/` donde pongo qué quiero que haga GitHub y cuándo. El mío se llama `stark-ci.yml`.

Esta es la primera ejecución, cuando solo tenía un job:

![Primera ejecución correcta](capturas/01-primera-ejecucion.png)

Las pruebas se ejecutan en una máquina Ubuntu de GitHub, no en mi ordenador, así que después del push lo puedo apagar. Python lo instala el propio workflow. Si ese paso fallara, el job se pararía ahí y no llegaría a las pruebas.

Dentro de los pasos, `uses` sirve para usar una acción ya hecha (por ejemplo `actions/checkout`, que descarga el código) y `run` para ejecutar un comando de terminal.

### 4.2. Eventos utilizados

- push: solo si es a `main`. Al subir `feature/ultron` no se ejecutó nada hasta que abrí la Pull Request.
- pull_request: al abrir una PR hacia `main` y cada vez que subo otro commit a esa rama.
- workflow_dispatch: para lanzarlo a mano con el botón Run workflow.

### 4.3. Jobs implementados

| Job | Qué hace |
|---|---|
| `validar-codigo` | Comprueba con `py_compile` que los `.py` no tienen errores de sintaxis |
| `ejecutar-pruebas` | Pasa las pruebas unitarias |
| `generar-informe` | Crea el informe y lo guarda como artefacto |

Los dos primeros van a la vez porque ninguno necesita al otro. El tercero lleva `needs` y espera a que los dos terminen bien. Si fallan las pruebas, no hay informe.

![Los tres jobs](capturas/06-tres-jobs.png)

## 5. Pruebas automatizadas

Número de pruebas: 10

- Las cinco del principio: contar héroes, obtenerlos, añadir uno, no duplicar y pedir un universo que no existe.
- Una para la Tierra-120703, la de Spider-Man.
- Cuatro para la función del reto (apartado 9).

`setUp()` deja los datos como al principio antes de cada prueba. Si no, el Hawkeye que añade una prueba seguiría ahí en la siguiente.

Resultado final: las 10 pasan, en local y en GitHub.

## 6. Error provocado

**¿Qué archivo se modificó?** `multiverso.py`, en la rama `feature/ultron`.

**¿Qué error se introdujo?** Un `+ 1` en `contar_heroes`:

```python
return len(obtener_heroes(universo)) + 1
```

El programa arranca igual, pero cuenta un héroe de más.

**¿Cómo se detectó?** Al abrir la Pull Request, STARK-CI salió en rojo. Fallaron `test_contar_heroes` y `test_evitar_duplicados`, las dos con `AssertionError: 4 != 3`. Las otras tres pasaron porque no miran cuántos héroes hay.

![Pull Request con el fallo](capturas/02-pr-ultron-fallo.png)

![Ejecución fallida](capturas/03-ejecucion-fallida.png)

![Registro con las pruebas que fallan](capturas/04-registro-del-fallo.png)

El `exit code 1` significa que el comando terminó con error. `unittest` lo devuelve cuando falla alguna prueba, y por eso GitHub marca el job como fallido.

**¿Cómo se solucionó?** Quitando el `+ 1` y subiendo otro commit a la misma rama. Como la PR seguía abierta, las pruebas se repitieron solas y salieron en verde. Se ven los dos commits, uno con la cruz y otro con el tick:

![Pull Request corregida](capturas/05-pr-ultron-corregida.png)

## 7. Pull Requests

| PR | Rama | Qué cambia |
|---|---|---|
| [#1](https://github.com/dvdvalencia3009-blip/stark-multiverso-actions/pull/1) | `feature/ultron` | El error y su corrección |
| [#2](https://github.com/dvdvalencia3009-blip/stark-multiverso-actions/pull/2) | `feature/universo-spiderman` | Añade la Tierra-120703 |
| [#3](https://github.com/dvdvalencia3009-blip/stark-multiverso-actions/pull/3) | `feature/transferir-heroe` | El reto individual y este README |

Conflictos encontrados: ninguno.

En la de Spider-Man no basta con añadir el universo en `multiverso.py`. También hay que ponerlo en el `setUp()` de las pruebas. En local, sin ese cambio, la prueba nueva fallaba con `0 != 2`.

![Pull Request de Spider-Man](capturas/07-pr-spiderman.png)

Las fusiones están hechas con `git merge --no-ff` desde la terminal y no con el botón de GitHub, para que no saliera mi correo personal en el commit.

Al terminar activé una regla (ruleset) para `main`: hay que pasar por Pull Request, y `Validar sintaxis Python` y `Ejecutar pruebas unitarias` tienen que estar en verde para poder fusionar. Sin ella GitHub avisa del fallo, pero deja fusionar igual.

## 8. Artefactos

- Nombre del artefacto: `informe-stark-multiverso`
- Contenido: `informe_multiverso.txt`, con la fecha, los héroes de cada universo y el total.
- ¿Para qué sirve? Para descargar algo que ha generado el workflow sin tener que subirlo al repositorio con un commit. Se borra a los 7 días.

Esta ejecución la lancé a mano (`workflow_dispatch`). El artefacto aparece abajo del todo:

![Ejecución manual con el artefacto](capturas/08-ejecucion-manual-y-artefacto.png)

El aviso amarillo es porque `upload-artifact@v4` usa Node 20, que está anticuado. No afecta al resultado, y he dejado la v4 porque es la del enunciado.

PENDIENTE: captura del informe descargado y abierto.

## 9. Reto individual

**Función implementada:** `transferir_heroe(origen, destino, heroe)`

Mueve un héroe de un universo a otro y devuelve `True`. Si el héroe no está en el origen, o si en el destino ya hay uno igual, devuelve `False` y no toca nada. Lo segundo hace falta porque Spider-Man está en dos universos: si lo borrara del origen sin poder añadirlo en el destino, se perdería uno.

**Pruebas creadas:**

| Prueba | Caso |
|---|---|
| `test_transferir_heroe` | Normal: Thor pasa de la 616 a la 838 |
| `test_transferir_a_universo_nuevo` | Límite: el destino no existe y se crea |
| `test_transferir_heroe_repetido_en_destino` | Límite: Spider-Man ya está en el destino |
| `test_transferir_heroe_que_no_existe` | Incorrecto: Batman no está en la 616 |

**Resultado del workflow:** correcto.

![Pull Request del reto](capturas/09-pr-reto.png)

![Ejecución del reto](capturas/10-ejecucion-reto.png)

## 10. Conclusiones

**¿Qué he aprendido?** PENDIENTE

**¿Qué dificultades he encontrado?** PENDIENTE

**¿Cómo utilizaría GitHub Actions en un proyecto real?** PENDIENTE
