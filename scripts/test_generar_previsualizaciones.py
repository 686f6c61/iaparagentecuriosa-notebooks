"""Pruebas del contrato de vistas previas sin renderizador ni dependencias externas."""
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
import zipfile

import generar_readme as catalogo
import generar_previsualizaciones as vistas


class Previsualizaciones(unittest.TestCase):
    def test_inventario_completo_y_rutas_sin_colisiones(self):
        ds,_ = catalogo.inventario()
        data = vistas.process(vistas.ROOT)
        self.assertEqual(set(data), {d["ruta"] for d in ds if d["autonomo"]})
        all_images = []
        for d in ds:
            if d["autonomo"]:
                p,q = vistas.image_paths(d)
                all_images.extend((p,q))
            else:
                p = Path("docs/img") / (Path(d["ruta"]).stem + ".webp")
                all_images.extend((p, p.parent/"min"/p.name))
        self.assertEqual(len(all_images),len(set(all_images)))
        self.assertNotEqual(data["Facsímil 17/18-laboratorio-integrador.ipynb"]["image_sha256"],
                            data["Facsímil 18/18-laboratorio-integrador.ipynb"]["image_sha256"])
        readme = catalogo.README.read_text()
        for p in all_images:
            self.assertEqual(readme.count(f'"{p.as_posix()}"'),1)

    def test_nueva_serie_sin_imagen_falla_y_no_desaparece(self):
        ds,_=catalogo.inventario()
        d=dict(next(d for d in ds if d["autonomo"]),ruta="Facsímil 20/01-futuro.ipynb",facsimil="Facsímil 20")
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/"scripts").mkdir()
            (root/vistas.RECIPES).write_text("{}")
            (root/vistas.MANIFEST).write_text("{}")
            with patch.object(catalogo,"inventario",return_value=([d],{})):
                with self.assertRaisesRegex(ValueError,"no cubre todos"):
                    vistas.process(root)
        with io.BytesIO() as buf:
            with zipfile.ZipFile(buf,"w") as z:
                z.writestr("output/result.svg",'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5 5"><title>Control</title></svg>')
            with zipfile.ZipFile(io.BytesIO(buf.getvalue())) as z:
                r=vistas.choose(z,None)
                self.assertEqual(r,{"mode":"svg","sources":["output/result.svg"]})
                self.assertEqual(vistas.evidence(z,r)[1],"Control")

    def test_generador_legado_no_acepta_kit_autonomo(self):
        import generar_imagenes
        ds,_=catalogo.inventario()
        with self.assertRaisesRegex(SystemExit,"kits autónomos"):
            generar_imagenes.resolver(next(d["ruta"] for d in ds if d["autonomo"]))
        legacy=next(d["ruta"] for d in ds if not d["autonomo"])
        self.assertEqual(generar_imagenes.resolver(legacy),(catalogo.RAIZ/legacy).resolve())

    def test_svg_externo_no_se_renderiza(self):
        for body in ('<image href="https://example.invalid/x.png"/>',
                     '<script>alert(1)</script>', '<rect style="fill:url(https://example.invalid/x)"/>'):
            with self.subTest(body=body):
                with io.BytesIO() as buf:
                    with zipfile.ZipFile(buf,"w") as z:
                        z.writestr("output/a.svg",f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 5 5"><title>Control</title>{body}</svg>')
                    with zipfile.ZipFile(io.BytesIO(buf.getvalue())) as z:
                        with self.assertRaisesRegex(ValueError,"SVG con"):
                            vistas.evidence(z,{"mode":"svg","sources":["output/a.svg"]})

    def test_datos_no_numericos_y_barra_invalida_se_rechazan(self):
        for value in (True,"1",None):
            with self.assertRaises(ValueError):
                vistas.get({"metric":value},"metric")
        with self.assertRaises(ValueError):
            vistas.chart_svg("Control","n", [("a",-1),("b",2)])
        with self.assertRaises(ValueError):
            vistas.line_svg("Control","n",[0,0],[("a",[1,2])])

    def test_huella_o_dimension_de_imagen_alterada(self):
        ds,_=catalogo.inventario()
        d=next(d for d in ds if d["autonomo"])
        rel=d["ruta"]
        old=json.loads((vistas.ROOT/vistas.MANIFEST).read_text())
        recipes=json.loads((vistas.ROOT/vistas.RECIPES).read_text())
        raw,kit=vistas.read_kit(vistas.ROOT,d)
        full,mini=vistas.image_paths(d)
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            (root/"scripts").mkdir()
            (root/vistas.MANIFEST).write_text(json.dumps({rel:old[rel]}))
            (root/vistas.RECIPES).write_text(json.dumps({rel:recipes[rel]}))
            for p in (full,mini):
                (root/p).parent.mkdir(parents=True,exist_ok=True)
                (root/p).write_bytes((vistas.ROOT/p).read_bytes())
            with patch.object(catalogo,"inventario",return_value=([d],{})), patch.object(vistas,"read_kit",return_value=(raw,kit)):
                self.assertEqual(set(vistas.process(root)),{rel})
                # Solo una nueva huella de notebook es aceptable al conservar
                # todas las fuentes/imagenes; un cambio de fuente debe fallar.
                changed=json.loads((root/vistas.MANIFEST).read_text())
                changed[rel]["notebook_sha256"]="0"*64
                (root/vistas.MANIFEST).write_text(json.dumps(changed))
                with self.assertRaisesRegex(ValueError,"desactualizada"):
                    vistas.process(root)
                vistas.process(root,refresh_notebooks=True)
                self.assertEqual(json.loads((root/vistas.MANIFEST).read_text())[rel],old[rel])
                original=(root/mini).read_bytes()
                (root/mini).write_bytes((root/full).read_bytes())
                with self.assertRaisesRegex(ValueError,"WebP inválido"):
                    vistas.process(root)
                (root/mini).write_bytes(original)
                m=json.loads((root/vistas.MANIFEST).read_text())
                m[rel]["sources_sha256"]={next(iter(m[rel]["sources_sha256"])):"0"*64}
                (root/vistas.MANIFEST).write_text(json.dumps(m))
                with self.assertRaisesRegex(ValueError,"desactualizada"):
                    vistas.process(root)
                with self.assertRaisesRegex(ValueError,"desactualizada"):
                    vistas.process(root,refresh_notebooks=True)
                (root/vistas.MANIFEST).write_text(json.dumps({rel:old[rel]}))
                (root/full.parent/"orphan.webp").write_bytes(original)
                with self.assertRaisesRegex(ValueError,"huérfanas"):
                    vistas.process(root)


if __name__=="__main__":
    unittest.main()
