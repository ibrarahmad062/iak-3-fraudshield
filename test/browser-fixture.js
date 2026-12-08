// Explicitly mocked provider for browser tests only. Never used by npm start.
const {createServer}=require('../server');
const result={summary:'A fictional bill. <script>alert(1)</script>',actions:'Check the issuer.',datesAmounts:'PKR 2450.',risks:'Late fee.',contact:'Issuing office.',uncertainties:'No real contact.'};
createServer({apiKey:'fixture-only',fetchImpl:async()=>{await new Promise(r=>setTimeout(r,100));return new Response(JSON.stringify({choices:[{finish_reason:'stop',message:{content:JSON.stringify(result)}}]}));}}).listen(3187,'127.0.0.1');
