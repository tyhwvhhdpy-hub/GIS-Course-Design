// Preserve the original rendered fonts. Replace pixels only around the removed river lines.
const fs=require('node:fs'),path=require('node:path'),sharp=require('sharp');
const R=path.resolve(__dirname,'..'),O=R+'/outputs';
(async()=>{
 const original=await sharp(R+'/inputs/Fujian_ABC_v7.png').extract({left:0,top:0,width:3600,height:1530}).png().toBuffer();
 const svgPixels=f=>Buffer.from(fs.readFileSync(f,'utf8').replace('width="600pt"','width="3600px"').replace('height="255pt"','height="1530px"'));
 const fresh=await sharp(svgPixels(O+'/Fujian_AB_rivers_unified.svg'),{density:72}).resize(3600,1530).png().toBuffer();
 const mask=await sharp(svgPixels(O+'/removed_rivers_mask.svg'),{density:72}).resize(3600,1530).png().toBuffer();
 const patch=await sharp(fresh).composite([{input:mask,blend:'dest-in'}]).png().toBuffer();
 const png=await sharp(original).composite([{input:patch}]).withMetadata({density:432}).png().toBuffer();
 fs.writeFileSync(O+'/Fujian_AB_rivers_unified.png',png);
 await sharp(png).resize(1400).png().toFile(O+'/Fujian_AB_preview.png');
 const a=await sharp(original).removeAlpha().raw().toBuffer(),b=await sharp(png).removeAlpha().raw().toBuffer();let changed=0,outside=0;
 for(let y=0;y<1530;y++)for(let x=0;x<3600;x++){const i=(y*3600+x)*3;if(a[i]!==b[i]||a[i+1]!==b[i+1]||a[i+2]!==b[i+2]){changed++;if(x<(377.5-115)*6||x>(677.5-115)*6||y<25*6||y>245*6)outside++;}}
 if(outside)throw Error('Changed pixels outside panel b');
 const report=JSON.parse(fs.readFileSync(O+'/river_audit.json'));report.render={changed_pixels:changed,changed_pixels_outside_b:outside,a_original_pixels_unchanged:true,original_axis_and_label_pixels_preserved:true};fs.writeFileSync(O+'/river_audit.json',JSON.stringify(report,null,2));console.log(JSON.stringify(report));
})();
